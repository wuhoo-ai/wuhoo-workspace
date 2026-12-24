#!/usr/bin/env python3.11
"""Wan3.0-Video(-Prime) / HappyWan generation via Token Plan DashScope async API.

Modes: t2v / first_frame / last_frame / first+last / reference(image|video|audio)
       / file / link (wan3.0 only) / edit / extend (happywan only).
Contracts: references/wan3-api-contract.md (verified 2026-11-17),
           references/happywan-api-contract.md (verified 2026-12-24).
"""

import argparse
import base64
import io
import json
import os
import sys
import time
from pathlib import Path

import httpx
import yaml
from PIL import Image

PRIME = "wan3.0-video-prime"
STANDARD = "wan3.0-video"
HAPPYWAN = "happywan"
HAPPYWAN_PRIME = "happywan-prime"
MODELS = (PRIME, STANDARD, HAPPYWAN, HAPPYWAN_PRIME)
# prime → standard fallback chains (per family; availability is region/time dependent)
FALLBACK = {PRIME: STANDARD, HAPPYWAN_PRIME: HAPPYWAN}
RESOLUTIONS = ("480P", "720P", "1080P", "4K")  # 4K: happywan-prime only
RATIOS = ("adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16",
          "UHD", "DCI")  # UHD/DCI: happywan 4K only
REFERENCE_TASK_TYPES = ("auto", "reference", "edit", "extend")  # happywan only
IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
VIDEO_SUFFIXES = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
AUDIO_SUFFIXES = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"}
JPEG_THRESHOLD = 4 * 1024 * 1024  # compress above this to avoid base64 WriteTimeout

# Per-family input limits (official contracts; client-side preflight)
FAMILY_LIMITS = {
    "wan3": {
        "max_image_bytes": 20 * 1024 * 1024,
        "ref_image": 10, "ref_video": 5, "ref_audio": 5,
        "ref_media_total_s": 15, "video_base64": True, "file_link": True,
        "duration": (2, 30), "prompt_chars": 20000,
    },
    "happywan": {
        "max_image_bytes": 30 * 1024 * 1024,
        "ref_image": 50, "ref_video": 10, "ref_audio": 10,
        "ref_media_total_s": 45, "video_base64": False, "file_link": False,
        "duration": (2, 45), "prompt_chars": 25000,
    },
}


def family(model: str) -> str:
    return "happywan" if model.startswith("happywan") else "wan3"


def limits(model: str) -> dict:
    return FAMILY_LIMITS[family(model)]


def load_env_file(env_path: Path) -> dict:
    env = {}
    if env_path.exists():
        for line in env_path.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def get_config():
    """Return (dashscope_root_url, api_key). Env loads FIRST (v1 NameError fix)."""
    env_vars = load_env_file(Path.home() / ".hermes" / ".env")
    env_vars = {**env_vars, **os.environ}

    config_path = Path.home() / ".hermes" / "config.yaml"
    base_url = env_vars.get("TOKEN_PLAN_BASE_URL", "").rstrip("/")
    if not base_url and config_path.exists():
        cfg = yaml.safe_load(config_path.read_text()) or {}
        model_cfg = cfg.get("model", {}) or {}
        base_url = (model_cfg.get("base_url") or "").rstrip("/")
        # Token Plan gateway scan: new-style providers/fallback_providers first,
        # legacy sections kept for older configs (v1 scan missed providers.qwen).
        sections = []
        providers = cfg.get("providers")
        if isinstance(providers, dict):
            sections.extend(providers.values())
        fp = cfg.get("fallback_providers")
        if isinstance(fp, list):
            sections.extend(fp)
        elif isinstance(fp, dict):
            sections.extend(fp.values())
        sections.extend([cfg.get("fallback_model"), cfg.get("llm"),
                         (cfg.get("auxiliary", {}) or {}).get("vision")])
        legacy = cfg.get("custom_providers")
        if isinstance(legacy, dict):
            sections.extend(legacy.values())
        for section in sections:
            if isinstance(section, dict):
                u = section.get("base_url", "") or ""
                if "token-plan" in u:
                    base_url = u.rstrip("/")
                    break

    api_key = env_vars.get("TOKEN_PLAN_API_KEY", "")
    if not api_key:
        raise ValueError("TOKEN_PLAN_API_KEY not found in env or ~/.hermes/.env")
    if not base_url:
        raise ValueError("No token-plan base_url found (config.yaml or TOKEN_PLAN_BASE_URL)")
    for suffix in ("/compatible-mode/v1", "/v1"):
        if base_url.endswith(suffix):
            base_url = base_url[: -len(suffix)]
            break
    return base_url, api_key


def prepare_image(path: str, max_bytes: int = 20 * 1024 * 1024) -> str:
    """Local image -> base64 data URL, enforcing model input limits.

    - RGBA/P-with-alpha -> composite over WHITE (guimei white-bg convention; API
      rejects/discourages transparent PNG).
    - side outside [240, 8000] -> rescale keeping aspect.
    - >4MB or alpha-converted or >max_bytes -> JPEG q85 (base64 WriteTimeout pitfall).
    max_bytes: wan3.0=20MB, happywan=30MB (pass limits(model)["max_image_bytes"]).
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Image not found: {path}")
    raw = p.read_bytes()
    img = Image.open(io.BytesIO(raw))
    had_alpha = img.mode in ("RGBA", "LA", "PA") or (
        img.mode == "P" and "transparency" in img.info)
    if had_alpha:
        img = img.convert("RGBA")
        bg = Image.new("RGB", img.size, (255, 255, 255))
        bg.paste(img, mask=img.split()[-1])
        img = bg
    elif img.mode != "RGB":
        img = img.convert("RGB")

    w, h = img.size
    rescaled = False
    if max(w, h) > 8000 or min(w, h) < 240:
        scale = min(8000 / max(w, h), max(240 / min(w, h), 1.0))
        if max(w, h) * scale > 8000:
            scale = 8000 / max(w, h)
        img = img.resize((max(240, int(w * scale)), max(240, int(h * scale))),
                         Image.Resampling.LANCZOS)
        rescaled = True
        print(f"  image rescaled {w}x{h} -> {img.size[0]}x{img.size[1]}")
    if max(img.size) / min(img.size) > 8:
        raise ValueError(f"Image aspect ratio > 8:1 ({img.size}), not accepted by API")

    suffix = p.suffix.lower()
    # rescaled forces re-encode: raw bytes would still carry the original size
    need_jpeg = (had_alpha or rescaled or len(raw) > JPEG_THRESHOLD
                 or suffix not in IMAGE_SUFFIXES)
    if need_jpeg or len(raw) > max_bytes:
        buf = io.BytesIO()
        img.save(buf, "JPEG", quality=85)
        data = buf.getvalue()
        mime = "image/jpeg"
        print(f"  image -> JPEG q85 ({len(data)/1024:.0f}KB, alpha={had_alpha})")
    else:
        data = raw
        mime = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
                ".bmp": "image/bmp", ".webp": "image/webp"}[suffix]
    if len(data) > max_bytes:
        raise ValueError(f"Image still >{max_bytes//1024//1024}MB after compression: {path}")
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"


def media_url(path_or_url: str, kind: str, model: str = PRIME) -> str:
    """Images go through prepare_image; video/audio local files -> raw base64.

    happywan: video base64 NOT accepted (official) — local video files rejected,
    must pass a public HTTP(S)/OSS URL. wan3.0: local video base64 allowed.
    """
    if path_or_url.startswith(("http://", "https://", "data:", "oss://")):
        return path_or_url
    p = Path(path_or_url)
    if not p.exists():
        raise FileNotFoundError(f"Media not found: {path_or_url}")
    lim = limits(model)
    if kind == "image":
        return prepare_image(path_or_url, max_bytes=lim["max_image_bytes"])
    if kind == "video" and not lim["video_base64"]:
        raise ValueError(
            f"{model} 不接受本地视频 base64（官方契约）：请把视频传到公网可访问的 "
            f"HTTP(S) URL 或 OSS 临时 URL 后再传入：{path_or_url}")
    size = p.stat().st_size
    video_cap = 200 * 1024 * 1024 if family(model) == "happywan" else 100 * 1024 * 1024
    limit = video_cap if kind == "video" else 15 * 1024 * 1024
    if size > limit:
        raise ValueError(f"{kind} file >{limit//1024//1024}MB: {path_or_url}")
    if size > 50 * 1024 * 1024:
        print(f"  WARNING: {size/1024/1024:.0f}MB {kind} as base64 risks write timeout; "
              "prefer a public URL", file=sys.stderr)
    mime = "video/mp4" if kind == "video" else "audio/mpeg"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


def build_media(args) -> list:
    model = getattr(args, "model", PRIME)
    media = []
    if args.image:
        media.append({"type": "first_frame", "url": media_url(args.image, "image", model)})
    if args.last_frame:
        media.append({"type": "last_frame", "url": media_url(args.last_frame, "image", model)})
    for x in args.ref_image or []:
        media.append({"type": "reference_image", "url": media_url(x, "image", model)})
    for x in args.ref_video or []:
        media.append({"type": "reference_video", "url": media_url(x, "video", model)})
    for x in args.ref_audio or []:
        media.append({"type": "reference_audio", "url": media_url(x, "audio", model)})
    if args.file:
        media.append({"type": "file", "url": args.file})
    if args.link:
        media.append({"type": "link", "url": args.link})
    validate_combo(media, model)
    return media


def validate_combo(media: list, model: str = PRIME):
    """Client-side preflight of official combo rules — reject before spending."""
    lim = limits(model)
    types = [m["type"] for m in media]
    n = {t: types.count(t) for t in set(types)}
    if n.get("first_frame", 0) > 1 or n.get("last_frame", 0) > 1:
        raise ValueError("first_frame/last_frame 各最多 1 张")
    if n.get("reference_image", 0) > lim["ref_image"]:
        raise ValueError(f"{model} reference_image 最多 {lim['ref_image']} 张")
    if n.get("reference_video", 0) > lim["ref_video"] or n.get("reference_audio", 0) > lim["ref_audio"]:
        raise ValueError(f"{model} reference_video/audio 各最多 {lim['ref_video']}/{lim['ref_audio']} 段")
    if not lim["file_link"] and (n.get("file", 0) or n.get("link", 0)):
        raise ValueError(f"{model} 不支持 file/link 输入（仅 wan3.0-* 支持文档/网页生视频）")
    if n.get("file", 0) + n.get("link", 0) > 1:
        raise ValueError("file 与 link 二选一，不可同传")
    frame_side = {"first_frame", "last_frame"} & set(types)
    ref_side = {"reference_image", "reference_video", "reference_audio",
                "file", "link"} & set(types)
    if frame_side and ref_side:
        raise ValueError("首帧/尾帧 与 reference_*/file/link 互斥，不可混用；"
                         "音频驱动请用 reference_image+reference_audio")


def build_parameters(args, media) -> dict:
    """Per-family parameter contract (wan3.0 vs happywan differ, see references)."""
    model = getattr(args, "model", PRIME)
    lim = limits(model)
    lo, hi = lim["duration"]
    duration = args.duration
    ratio = args.ratio
    resolution = args.resolution
    types = {m["type"] for m in media}
    has_frames = bool(types & {"first_frame", "last_frame"})
    has_ref = bool(types & {"reference_image", "reference_video", "reference_audio"})

    if family(model) == "happywan":
        if resolution == "4K" and model != HAPPYWAN_PRIME:
            raise ValueError("4K 仅 happywan-prime 支持；标准版 happywan 传 4K 会报错")
        if ratio in ("UHD", "DCI") and resolution != "4K":
            raise ValueError("UHD/DCI 画幅仅 4K 分辨率可用（happywan-prime）")
        dyn = getattr(args, "dynamic_range", "sdr") or "sdr"
        if dyn == "hdr" and resolution != "4K":
            raise ValueError("hdr 动态范围仅 4K 分辨率支持")
        task_type = getattr(args, "reference_task_type", "auto") or "auto"
        if task_type in ("edit", "extend"):
            if "reference_video" not in types:
                raise ValueError(f"{task_type} 任务必须包含 reference_video")
            if task_type == "extend" and (types - {"reference_video"}):
                raise ValueError("extend 任务输入素材仅限 reference_video，不可混入图片/音频")
            if ratio != "adaptive":
                print(f"  NOTE: {task_type} 任务强制 ratio=adaptive（原 {ratio}）", file=sys.stderr)
                ratio = "adaptive"
            if task_type == "edit" and duration != -1:
                print(f"  NOTE: edit 任务强制 duration=-1（原 {duration}）", file=sys.stderr)
                duration = -1
        elif (has_frames or not media) and task_type != "auto":
            raise ValueError("文生视频/图生视频(首尾帧)任务的 reference_task_type 必须为 auto")
        if duration != -1 and not (lo <= duration <= hi):
            raise ValueError(f"{model} duration 须为 [{lo},{hi}] 整数或 -1(智能时长)")
        params = {
            "reference_task_type": task_type,
            "resolution": resolution,
            "ratio": ratio,
            "duration": duration,
            "audio": args.audio,
            "watermark": args.watermark,
        }
        if getattr(args, "return_last_frame", False):
            params["return_last_frame"] = True
        fmt = getattr(args, "output_format", "mp4") or "mp4"
        if fmt != "mp4":
            if resolution == "4K":
                raise ValueError("4K 分辨率暂不支持 mov 输出")
            params["output_format"] = fmt
        if dyn != "sdr":
            params["dynamic_range"] = dyn
        if args.seed is not None:
            print("  NOTE: happywan 无 seed 参数，已忽略", file=sys.stderr)
        if getattr(args, "prompt_extend", False):
            print("  NOTE: happywan 无 prompt_extend 参数，已忽略（提示词原样提交）", file=sys.stderr)
        return params

    # wan3.0 family (original contract)
    if duration != -1 and not (lo <= duration <= hi):
        raise ValueError(f"{model} duration 须为 [{lo},{hi}] 整数或 -1(智能时长)")
    if resolution == "4K":
        raise ValueError("wan3.0-* 不支持 4K 分辨率")
    if ratio in ("UHD", "DCI"):
        raise ValueError("UHD/DCI 画幅为 happywan 4K 专用")
    params = {
        "resolution": resolution,
        "ratio": ratio,
        "duration": duration,
        "audio": args.audio,
        "watermark": args.watermark,
    }
    has_doc = any(m["type"] in ("file", "link") for m in media)
    params["prompt_extend"] = True if has_doc else args.prompt_extend
    if args.seed is not None:
        if not (-1 <= args.seed <= 2147483647):
            raise ValueError("seed 取值 -1 或 [0,2147483647]")
        params["seed"] = args.seed
    return params


def submit_task(base_url, api_key, body) -> dict:
    url = f"{base_url}/api/v1/services/aigc/video-generation/video-synthesis"
    resp = httpx.post(url, headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "X-DashScope-Async": "enable",
    }, json=body, timeout=600)
    return {"http": resp.status_code, "json": resp.json() if resp.content else {}}


def model_unavailable(result: dict) -> bool:
    if result["http"] == 200:
        return False
    j = result["json"]
    code = str(j.get("code", ""))
    msg = str(j.get("message", "")).lower()
    return ("model" in code.lower()
            or ("model" in msg and any(k in msg for k in
                ("not exist", "not found", "not support", "unsupported", "invalid",
                 "不存在", "不支持"))))


def poll_task(task_id, base_url, api_key, max_wait) -> dict | None:
    url = f"{base_url}/api/v1/tasks/{task_id}"
    headers = {"Authorization": f"Bearer {api_key}"}
    deadline = time.time() + max_wait
    net_errors = 0
    while time.time() < deadline:
        try:
            resp = httpx.get(url, headers=headers, timeout=30)
        except httpx.HTTPError as e:
            # 轮询连接瞬断（如 RemoteProtocolError: Server disconnected）不应杀掉整个续查进程
            net_errors += 1
            print(f"  [poll net error {net_errors}] {type(e).__name__}: {str(e)[:120]} — retry in 15s", file=sys.stderr)
            if net_errors >= 10:
                print(f"Error: {net_errors} consecutive poll network errors — resume with --task-id {task_id}", file=sys.stderr)
                return None
            time.sleep(15)
            continue
        net_errors = 0
        if resp.status_code != 200:
            print(f"Poll error: HTTP {resp.status_code} {resp.text[:200]}", file=sys.stderr)
            return None
        data = resp.json()
        status = (data.get("output") or {}).get("task_status", "")
        if status == "SUCCEEDED":
            return data
        if status in ("FAILED", "CANCELED", "UNKNOWN"):
            msg = (data.get("output") or {}).get("message", "")
            print(f"Task {status}: {msg}", file=sys.stderr)
            return None
        print(f"  [{status}] {time.strftime('%H:%M:%S')} waiting...", file=sys.stderr)
        time.sleep(15)
    print(f"Timed out after {max_wait}s — resume with --task-id {task_id}", file=sys.stderr)
    return None


def download_with_retry(url, max_attempts=3) -> bytes:
    last = None
    for i in range(max_attempts):
        try:
            r = httpx.get(url, timeout=300, follow_redirects=True)
            if r.status_code == 200 and r.content:
                return r.content
            last = f"HTTP {r.status_code}, {len(r.content)}B"
        except Exception as e:
            last = f"{type(e).__name__}: {str(e)[:120]}"
        print(f"  download attempt {i+1}/{max_attempts} failed: {last}", file=sys.stderr)
        time.sleep(5 * (i + 1))
    print(f"Error: download failed after {max_attempts} attempts: {last}", file=sys.stderr)
    sys.exit(1)


def finish(data, task_id, args, model_used, fallback_note, prompt, params):
    out = data.get("output") or {}
    video_url = out.get("video_url") or ""
    if not video_url:
        results = out.get("results") or []
        video_url = results[0].get("url", "") if results else ""
    if not video_url:
        print(f"Error: no video URL in response: {json.dumps(data)[:500]}", file=sys.stderr)
        sys.exit(1)
    ts = time.strftime("%Y%m%d_%H%M%S")
    if args.output:
        video_path = Path(args.output).expanduser()
    else:
        prefix = "happywan" if family(model_used) == "happywan" else "wan3"
        video_path = Path.home() / ".hermes" / "video_cache" / f"{prefix}_{ts}.mp4"
    video_path.parent.mkdir(parents=True, exist_ok=True)
    print("Downloading video...")
    content = download_with_retry(video_url)
    video_path.write_bytes(content)
    if video_path.stat().st_size < 1024:
        print(f"Error: downloaded file too small ({video_path.stat().st_size}B)", file=sys.stderr)
        sys.exit(1)
    usage = data.get("usage") or {}
    last_frame_url = out.get("last_frame_url") or ""
    last_frame_path = None
    if last_frame_url:
        lf = video_path.with_name(video_path.stem + "_lastframe.jpg")
        print("Downloading last frame (return_last_frame)...")
        lf.write_bytes(download_with_retry(last_frame_url))
        last_frame_path = str(lf)
        print(f"Last frame saved to: {lf}")
    sidecar = {
        "task_id": task_id, "model_requested": args.model, "model_used": model_used,
        "fallback": fallback_note, "prompt": prompt, "parameters": params,
        "usage": usage, "video_url": video_url,
        "last_frame_url": last_frame_url or None, "last_frame_file": last_frame_path,
        "submit_time": out.get("submit_time"), "end_time": out.get("end_time"),
        "saved_at": time.strftime("%F %T %z"),
        "file": str(video_path), "bytes": video_path.stat().st_size,
    }
    sidecar_path = video_path.with_suffix(".json")
    sidecar_path.write_text(json.dumps(sidecar, ensure_ascii=False, indent=1))
    mb = video_path.stat().st_size / 1024 / 1024
    print(f"Video saved to: {video_path} ({mb:.1f} MB)")
    print(f"Sidecar: {sidecar_path}")
    print(f"Usage: duration={usage.get('duration')}s fps={usage.get('fps')} "
          f"SR={usage.get('SR')} ratio={usage.get('ratio')}")
    if usage.get("input_video_duration") or usage.get("output_video_duration"):
        print(f"  input_video={usage.get('input_video_duration')}s "
              f"output_video={usage.get('output_video_duration')}s "
              f"dynamic_range={usage.get('dynamic_range')}")
    if fallback_note:
        print(f"NOTE: {fallback_note}")


def write_submit_sidecar(video_path, task_id, args, model_used, fallback_note, params):
    """--submit-only: persist submission facts so a later --task-id resume can merge them.

    Without this, the resume CLI defaults (--model wan3.0-video-prime, no prompt, {})
    would masquerade as model_requested/parameters in the final sidecar."""
    if not video_path:
        return None
    sp = Path(video_path).expanduser().with_suffix(".json")
    sp.parent.mkdir(parents=True, exist_ok=True)
    sub = {
        "task_id": task_id, "model_requested": args.model, "model_used": model_used,
        "fallback": fallback_note, "prompt": args.prompt, "parameters": params,
        "submit_time": time.strftime("%F %T.%f")[:-3], "status": "SUBMITTED",
    }
    sp.write_text(json.dumps(sub, ensure_ascii=False, indent=1))
    return sp


def load_prev_sidecar(video_path, task_id):
    """--task-id resume: return the submit-time sidecar when it matches this task_id."""
    if not video_path:
        return None
    sp = Path(video_path).expanduser().with_suffix(".json")
    if not sp.is_file():
        return None
    try:
        prev = json.loads(sp.read_text(encoding="utf-8"))
    except Exception:
        return None
    if prev.get("task_id") != task_id:
        return None
    return prev


def main():
    ap = argparse.ArgumentParser(description="Wan3.0-Video(-Prime) / HappyWan via Token Plan")
    ap.add_argument("--prompt", "-p", default=None)
    ap.add_argument("--model", "-m", default=PRIME, choices=MODELS)
    ap.add_argument("--image", "-i", default=None, help="first frame image")
    ap.add_argument("--last-frame", default=None, help="last frame image")
    ap.add_argument("--ref-image", action="append", help="reference image (repeatable; wan3.0<=10, happywan<=50)")
    ap.add_argument("--ref-video", action="append", help="reference video (repeatable; wan3.0<=5/15s, happywan<=10/45s; happywan requires public URL)")
    ap.add_argument("--ref-audio", action="append", help="reference audio (repeatable; wan3.0<=5/15s, happywan<=10/45s)")
    ap.add_argument("--file", default=None, help="document URL (wan3.0 only; forces prompt_extend=true)")
    ap.add_argument("--link", default=None, help="web page URL (wan3.0 only; forces prompt_extend=true)")
    ap.add_argument("--resolution", "-r", default="720P", choices=RESOLUTIONS,
                    help="480P/720P/1080P; 4K only happywan-prime")
    ap.add_argument("--ratio", default="adaptive", choices=RATIOS,
                    help="UHD/DCI only happywan 4K")
    ap.add_argument("--duration", "-d", type=int, default=5,
                    help="wan3.0 [2,30] / happywan [2,45]; -1=smart")
    ap.add_argument("--audio", action=argparse.BooleanOptionalAction, default=True)
    ap.add_argument("--prompt-extend", action=argparse.BooleanOptionalAction, default=False,
                    help="wan3.0 only; happywan has no such param (ignored)")
    ap.add_argument("--watermark", action="store_true", default=False)
    ap.add_argument("--seed", type=int, default=None, help="wan3.0 only; happywan ignores")
    ap.add_argument("--reference-task-type", default="auto", choices=REFERENCE_TASK_TYPES,
                    help="happywan only: auto/reference/edit/extend")
    ap.add_argument("--return-last-frame", action="store_true",
                    help="happywan only: also return last-frame JPEG (chaining)")
    ap.add_argument("--output-format", default="mp4", choices=("mp4", "mov"),
                    help="happywan only; 4K forces mp4")
    ap.add_argument("--dynamic-range", default="sdr", choices=("sdr", "hdr"),
                    help="happywan only; hdr requires 4K")
    ap.add_argument("--output", "-o", default=None)
    ap.add_argument("--max-wait", type=int, default=1200)
    ap.add_argument("--submit-only", action="store_true")
    ap.add_argument("--task-id", default=None, help="resume polling/download of existing task")
    args = ap.parse_args()

    base_url, api_key = get_config()

    if args.task_id:
        data = poll_task(args.task_id, base_url, api_key, args.max_wait)
        if data is None:
            sys.exit(1)
        prev = load_prev_sidecar(args.output, args.task_id)
        if prev:
            args.model = prev.get("model_requested") or args.model
            finish(data, args.task_id, args, prev.get("model_used") or args.model,
                   prev.get("fallback"), prev.get("prompt") or args.prompt,
                   prev.get("parameters") or {})
        else:
            print("NOTE: no matching submission sidecar at --output; resume CLI defaults "
                  "(model/prompt/parameters) will be recorded in sidecar", file=sys.stderr)
            finish(data, args.task_id, args, args.model, None, args.prompt, {})
        return

    if not args.prompt:
        ap.error("--prompt is required (unless --task-id)")
    max_chars = limits(args.model)["prompt_chars"]
    if len(args.prompt) > max_chars:
        print(f"WARNING: prompt {len(args.prompt)} chars > {args.model} limit {max_chars}; "
              "API will truncate the tail", file=sys.stderr)
    media = build_media(args)
    params = build_parameters(args, media)
    body = {"model": args.model, "input": {"prompt": args.prompt}, "parameters": params}
    if media:
        body["input"]["media"] = media
    mode = "t2v" if not media else "+".join(m["type"] for m in media)
    print(f"Model: {args.model} | mode: {mode} | {params['resolution']} {params['ratio']} "
          f"{params['duration']}s audio={args.audio}"
          + (f" | task={params['reference_task_type']}" if family(args.model) == "happywan" else ""))

    result = submit_task(base_url, api_key, body)
    fallback_note = None
    model_used = args.model
    if result["http"] != 200 and args.model in FALLBACK and model_unavailable(result):
        fb = FALLBACK[args.model]
        fallback_note = (f"{args.model} unavailable here (HTTP {result['http']}: "
                         f"{json.dumps(result['json'], ensure_ascii=False)[:200]}); "
                         f"fell back to {fb}")
        print(f"WARNING: {fallback_note}", file=sys.stderr)
        body["model"] = fb
        model_used = fb
        result = submit_task(base_url, api_key, body)
    if result["http"] != 200:
        print(f"Error: HTTP {result['http']}\n{json.dumps(result['json'], ensure_ascii=False)}",
              file=sys.stderr)
        sys.exit(1)
    task_id = (result["json"].get("output") or {}).get("task_id")
    if not task_id:
        print(f"Error: no task_id: {result['json']}", file=sys.stderr)
        sys.exit(1)
    print(f"Task submitted: {task_id} (model_used={model_used})")
    if args.submit_only:
        sp = write_submit_sidecar(args.output, task_id, args, model_used, fallback_note, params)
        if sp:
            print(f"Submission sidecar: {sp} (resume --task-id merges model/parameters from it)")
        print(f"Resume: python3.11 {Path(__file__).resolve()} --task-id {task_id} "
              f"--output <path.mp4>")
        return
    data = poll_task(task_id, base_url, api_key, args.max_wait)
    if data is None:
        sys.exit(1)
    finish(data, task_id, args, model_used, fallback_note, args.prompt, params)


if __name__ == "__main__":
    main()