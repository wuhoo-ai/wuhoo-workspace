"""Zero-cost unit tests for gen_video.py — no API calls, no credit spend.

Run: python3.11 -m pytest skills/shared/wuhoo-video-generation/tests/ -v
"""
import base64
import io
import subprocess
import sys
from pathlib import Path

import pytest
from PIL import Image

import gen_video as gv

SCRATCH = Path("/home/admin/.hermes/cache/scratch")


def _decode(url):
    assert url.startswith("data:image/")
    return Image.open(io.BytesIO(base64.b64decode(url.split(",", 1)[1])))


class TestCli:
    def test_help_surface(self):
        r = subprocess.run(
            [sys.executable, str(Path(gv.__file__).resolve()), "--help"],
            capture_output=True, text=True, timeout=30)
        assert r.returncode == 0, r.stderr
        for token in ("--last-frame", "--ref-image", "--ref-audio", "--submit-only",
                      "--task-id", "--no-audio", "--prompt-extend", "wan3.0-video-prime"):
            assert token in r.stdout, f"missing {token}"

    def test_prompt_required(self):
        r = subprocess.run(
            [sys.executable, str(Path(gv.__file__).resolve())],
            capture_output=True, text=True, timeout=30)
        assert r.returncode != 0
        assert "--prompt" in r.stderr


class TestConfig:
    def test_discovery_no_secret_leak(self):
        base, key = gv.get_config()
        assert "token-plan" in base and base.endswith("aliyuncs.com")
        assert "/compatible-mode" not in base and not base.endswith("/v1")
        assert len(key) > 10  # presence only, never printed


class TestImagePrep:
    def test_rgba_white_composite(self, tmp_path):
        p = tmp_path / "rgba.png"
        img = Image.new("RGBA", (512, 768), (200, 30, 30, 128))
        # left half fully transparent; sample far from the color edge
        for x in range(256):
            for y in range(768):
                img.putpixel((x, y), (0, 0, 0, 0))
        img.save(p)
        out = _decode(gv.prepare_image(str(p)))
        assert out.mode == "RGB" and out.size == (512, 768)
        px = out.getpixel((128, 384))
        assert min(px) >= 250, f"transparent region not white: {px}"

    def test_oversize_rescale_reencodes(self, tmp_path):
        p = tmp_path / "big.png"
        Image.new("RGB", (9000, 1200), (10, 20, 30)).save(p)
        out = _decode(gv.prepare_image(str(p)))
        assert max(out.size) <= 8000 and min(out.size) >= 240, out.size
        assert max(out.size) / min(out.size) <= 8, out.size

    def test_aspect_over_8to1_rejected(self, tmp_path):
        p = tmp_path / "wide.png"
        Image.new("RGB", (9000, 1000), (10, 20, 30)).save(p)
        with pytest.raises(ValueError, match="8:1"):
            gv.prepare_image(str(p))

    def test_small_image_upscaled_to_240(self, tmp_path):
        p = tmp_path / "tiny.png"
        Image.new("RGB", (100, 100), (1, 2, 3)).save(p)
        out = _decode(gv.prepare_image(str(p)))
        assert min(out.size) >= 240, out.size


class TestComboPreflight:
    def test_frame_and_reference_mutually_exclusive(self):
        with pytest.raises(ValueError, match="互斥"):
            gv.validate_combo([{"type": "first_frame", "url": "x"},
                               {"type": "reference_image", "url": "y"}])

    def test_file_link_exclusive(self):
        with pytest.raises(ValueError):
            gv.validate_combo([{"type": "file", "url": "x"},
                               {"type": "link", "url": "y"}])

    def test_valid_r2v_combo(self):
        gv.validate_combo([{"type": "reference_image", "url": "x"},
                           {"type": "reference_audio", "url": "y"}])

    def test_ref_image_limit_10(self):
        with pytest.raises(ValueError):
            gv.validate_combo([{"type": "reference_image", "url": "x"}] * 11)

    def test_double_first_frame_rejected(self):
        with pytest.raises(ValueError):
            gv.validate_combo([{"type": "first_frame", "url": "x"},
                               {"type": "first_frame", "url": "y"}])


class TestParameters:
    def _args(self, **kw):
        class A:
            resolution = "720P"; ratio = "adaptive"; duration = 5
            audio = True; watermark = False; prompt_extend = False; seed = None
        a = A()
        for k, v in kw.items():
            setattr(a, k, v)
        return a

    def test_defaults(self):
        p = gv.build_parameters(self._args(), [])
        assert p == {"resolution": "720P", "ratio": "adaptive", "duration": 5,
                     "audio": True, "watermark": False, "prompt_extend": False}

    def test_duration_range(self):
        with pytest.raises(ValueError):
            gv.build_parameters(self._args(duration=31), [])
        with pytest.raises(ValueError):
            gv.build_parameters(self._args(duration=1), [])
        assert gv.build_parameters(self._args(duration=-1), [])["duration"] == -1
        assert gv.build_parameters(self._args(duration=30), [])["duration"] == 30

    def test_doc_forces_prompt_extend(self):
        p = gv.build_parameters(self._args(), [{"type": "link", "url": "https://x"}])
        assert p["prompt_extend"] is True

    def test_seed_bounds(self):
        with pytest.raises(ValueError):
            gv.build_parameters(self._args(seed=2147483648), [])
        assert gv.build_parameters(self._args(seed=0), [])["seed"] == 0


class TestFallbackDetection:
    def test_model_not_exist_triggers(self):
        assert gv.model_unavailable(
            {"http": 400, "json": {"code": "InvalidParameter",
                                   "message": "Model not exist"}}) is True

    def test_content_block_does_not_trigger(self):
        assert gv.model_unavailable(
            {"http": 400, "json": {"code": "DataInspectionFailed",
                                   "message": "content blocked"}}) is False

    def test_success_never_triggers(self):
        assert gv.model_unavailable({"http": 200, "json": {}}) is False


class TestHappywanParameters:
    def _args(self, **kw):
        class A:
            model = "happywan"
            resolution = "720P"; ratio = "16:9"; duration = 45
            audio = True; watermark = False; prompt_extend = False; seed = None
            reference_task_type = "auto"; return_last_frame = False
            output_format = "mp4"; dynamic_range = "sdr"
        a = A()
        for k, v in kw.items():
            setattr(a, k, v)
        return a

    def test_duration_45_ok_46_rejected(self):
        p = gv.build_parameters(self._args(), [])
        assert p["duration"] == 45 and p["reference_task_type"] == "auto"
        with pytest.raises(ValueError):
            gv.build_parameters(self._args(duration=46), [])
        with pytest.raises(ValueError):
            gv.build_parameters(self._args(duration=1), [])
        assert gv.build_parameters(self._args(duration=-1), [])["duration"] == -1

    def test_no_seed_no_prompt_extend(self):
        p = gv.build_parameters(self._args(seed=42, prompt_extend=True), [])
        assert "seed" not in p and "prompt_extend" not in p

    def test_4k_requires_prime(self):
        with pytest.raises(ValueError, match="4K"):
            gv.build_parameters(self._args(resolution="4K"), [])
        p = gv.build_parameters(self._args(model="happywan-prime", resolution="4K",
                                           ratio="UHD", dynamic_range="hdr"), [])
        assert p["dynamic_range"] == "hdr" and p["ratio"] == "UHD"

    def test_reference_mode(self):
        media = [{"type": "reference_image", "url": "x"},
                 {"type": "reference_image", "url": "y"}]
        p = gv.build_parameters(self._args(reference_task_type="reference"), media)
        assert p["reference_task_type"] == "reference"

    def test_t2v_must_be_auto(self):
        with pytest.raises(ValueError, match="auto"):
            gv.build_parameters(self._args(reference_task_type="reference"), [])

    def test_edit_forces_adaptive_and_smart_duration(self):
        media = [{"type": "reference_video", "url": "https://x/v.mp4"}]
        p = gv.build_parameters(self._args(reference_task_type="edit",
                                           ratio="16:9", duration=10), media)
        assert p["ratio"] == "adaptive" and p["duration"] == -1

    def test_extend_video_only(self):
        media = [{"type": "reference_video", "url": "https://x/v.mp4"},
                 {"type": "reference_image", "url": "y"}]
        with pytest.raises(ValueError, match="extend"):
            gv.build_parameters(self._args(reference_task_type="extend"), media)

    def test_return_last_frame_and_mov(self):
        p = gv.build_parameters(self._args(return_last_frame=True, output_format="mov"), [])
        assert p["return_last_frame"] is True and p["output_format"] == "mov"


class TestHappywanCombo:
    def test_ref_image_limit_50(self):
        gv.validate_combo([{"type": "reference_image", "url": "x"}] * 50, "happywan")
        with pytest.raises(ValueError):
            gv.validate_combo([{"type": "reference_image", "url": "x"}] * 51, "happywan")

    def test_file_link_rejected(self):
        with pytest.raises(ValueError, match="file/link"):
            gv.validate_combo([{"type": "link", "url": "https://x"}], "happywan")

    def test_wan_limits_unchanged(self):
        with pytest.raises(ValueError):
            gv.validate_combo([{"type": "reference_image", "url": "x"}] * 11, "wan3.0-video")

    def test_local_video_rejected_for_happywan(self, tmp_path):
        p = tmp_path / "v.mp4"
        p.write_bytes(b"\x00" * 1024)
        with pytest.raises(ValueError, match="base64"):
            gv.media_url(str(p), "video", "happywan")
        url = gv.media_url(str(p), "video", "wan3.0-video")
        assert url.startswith("data:video/mp4;base64,")


class TestHappywanCli:
    def test_help_surface(self):
        r = subprocess.run(
            [sys.executable, str(Path(gv.__file__).resolve()), "--help"],
            capture_output=True, text=True, timeout=30)
        assert r.returncode == 0, r.stderr
        for token in ("happywan", "--reference-task-type", "--return-last-frame",
                      "--output-format", "--dynamic-range", "4K"):
            assert token in r.stdout, f"missing {token}"

    def test_fallback_chain_defined(self):
        assert gv.FALLBACK[gv.HAPPYWAN_PRIME] == gv.HAPPYWAN
        assert gv.FALLBACK[gv.PRIME] == gv.STANDARD


class TestResumeSidecarMerge:
    """submit-only writes a submission sidecar; --task-id resume merges model/params from it."""

    class _Args:
        model = "happywan"
        prompt = "月下屋顶"

    def test_submit_sidecar_roundtrip(self, tmp_path):
        out = str(tmp_path / "seg.mp4")
        sp = gv.write_submit_sidecar(out, "tid-1", self._Args(), "happywan", None,
                                     {"duration": 45, "ratio": "16:9"})
        assert sp == tmp_path / "seg.json" and sp.is_file()
        prev = gv.load_prev_sidecar(out, "tid-1")
        assert prev["model_requested"] == "happywan" and prev["model_used"] == "happywan"
        assert prev["parameters"] == {"duration": 45, "ratio": "16:9"}
        assert prev["prompt"] == "月下屋顶" and prev["status"] == "SUBMITTED"

    def test_task_id_mismatch_returns_none(self, tmp_path):
        out = str(tmp_path / "seg.mp4")
        gv.write_submit_sidecar(out, "tid-1", self._Args(), "happywan", None, {})
        assert gv.load_prev_sidecar(out, "tid-other") is None

    def test_missing_or_corrupt_or_no_output(self, tmp_path):
        assert gv.load_prev_sidecar(None, "tid-1") is None
        assert gv.load_prev_sidecar(str(tmp_path / "x.mp4"), "tid-1") is None
        (tmp_path / "x.json").write_text("{not json")
        assert gv.load_prev_sidecar(str(tmp_path / "x.mp4"), "tid-1") is None
        assert gv.write_submit_sidecar(None, "tid-1", self._Args(), "happywan", None, {}) is None

class TestPollRetry:
    """poll_task 容错（2026-12-24 T5c 实证: 轮询连接瞬断曾杀掉续查进程）。"""

    class _Resp:
        status_code = 200
        text = ""

        def json(self):
            return {"output": {"task_status": "SUCCEEDED", "video_url": "http://x"}}

    def _patch(self, monkeypatch, fake_get):
        monkeypatch.setattr(gv.httpx, "get", fake_get)
        monkeypatch.setattr(gv.time, "sleep", lambda s: None)

    def test_transient_net_error_retried(self, monkeypatch, capsys):
        calls = {"n": 0}

        def fake_get(url, headers=None, timeout=None):
            calls["n"] += 1
            if calls["n"] == 1:
                raise gv.httpx.RemoteProtocolError("Server disconnected without sending a response.")
            return self._Resp()

        self._patch(monkeypatch, fake_get)
        data = gv.poll_task("tid", "http://base", "key", 30)
        assert calls["n"] == 2 and data["output"]["task_status"] == "SUCCEEDED"
        assert "poll net error 1" in capsys.readouterr().err

    def test_too_many_net_errors_gives_up(self, monkeypatch, capsys):
        calls = {"n": 0}

        def fake_get(url, headers=None, timeout=None):
            calls["n"] += 1
            raise gv.httpx.RemoteProtocolError("boom")

        self._patch(monkeypatch, fake_get)
        assert gv.poll_task("tid", "http://base", "key", 30) is None
        assert calls["n"] == 10
        assert "10 consecutive poll network errors" in capsys.readouterr().err
