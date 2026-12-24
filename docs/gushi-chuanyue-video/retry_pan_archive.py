#!/usr/bin/env python3.11
"""古诗穿越 mp4 网盘补归档重试（百度离线回源风控冷却后自动入库）。

由 cron 每 30min 调用。逻辑：
- 先 meta 精确字节查每段 mp4 是否已在网盘，已在则跳过（防重复文件）。
- 对缺失段调 offline_deliver.py 离线回源；add_task 返回 404 HTML（JSONDecodeError）
  = 写接口风控未恢复 → 立即停手不连打，留待下次 run。
- 全部入库 → 写 DONE 标志 + 微信通知；后续 run no-op。
- 超过 48 次 run（约 24h）仍未恢复 → 写 DONE + 通知降级直链交付，停止重试。
凭证只经 offline_deliver.py 从 0600 credentials.env 读取，永不打印值。
"""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

HOME = Path.home()
S = HOME / 'wuhoo-workspace/skills/shared/wuhoo-netdisk/scripts'
PROJ = HOME / 'wuhoo-workspace/docs/gushi-chuanyue-video'
PAN = '/wuhoo-assets/视频/gushi-chuanyue-20261224'
DONE = PROJ / 'out/.pan-archive-done'
STATE = PROJ / 'out/.pan-archive-state.json'
WEIXIN = 'weixin:o9cq804F5CLA_CCnVkVftOlzExYg@im.wechat'
SIZE_RE = re.compile(r'文件大小\s*[:：]?\s*(\d+)')

# (seg, 文件名, media-temp 直链, 精确字节)
VIDEOS = [
    ('seg-01-v2', 'seg-01-v2.mp4', 'https://wuhoo.shanavasa.click/media-temp/1698b95a8a5843dcb97f0871ad28e03d/seg-01-v2.mp4', 39375666),
    ('seg-02', 'seg-02.mp4', 'https://wuhoo.shanavasa.click/media-temp/473ca15968f005b8c53f062f92183c91/seg-02.mp4', 44625743),
    ('seg-03', 'seg-03.mp4', 'https://wuhoo.shanavasa.click/media-temp/613ce1bc40f9f2f8077b8ba5ec53772f/seg-03.mp4', 43528421),
    ('seg-04', 'seg-04.mp4', 'https://wuhoo.shanavasa.click/media-temp/c17ebdb294dd4d8ab3d1c383ac8a2aaf/seg-04.mp4', 39812918),
]


def pcs(*a):
    return subprocess.run(['bash', str(S / 'pcs.sh'), *a], capture_output=True, text=True, timeout=120)


def on_pan(seg, name, size):
    r = pcs('meta', f'{PAN}/{seg}/{name}')
    m = SIZE_RE.search(r.stdout + r.stderr)
    return bool(m and int(m.group(1)) == size)


def notify(msg):
    subprocess.run(['hermes', 'send', '-t', WEIXIN, msg, '--json'], capture_output=True, text=True, timeout=60)


def pending():
    return [v for v in VIDEOS if not on_pan(v[0], v[1], v[3])]


def finish(msg):
    DONE.write_text(time.strftime('%Y-%m-%d %H:%M:%S') + '\n')
    notify(msg)
    print(msg)


def main():
    if DONE.exists():
        print('DONE flag exists, no-op')
        return 0
    state: dict = json.loads(STATE.read_text()) if STATE.exists() else {'runs': 0}
    state['runs'] = state.get('runs', 0) + 1

    if not pending():
        finish('【古诗穿越】4 段缺失成片已全部补入百度网盘 ✅\nseg-01-v2/02/03/04 的 mp4 已离线回源入库，字节校验一致。\n目录 /wuhoo-assets/视频/gushi-chuanyue-20261224/\n至此 5 首古诗（含山行精修版）全部网盘配对归档完成。')
        return 0
    if state['runs'] > 48:
        finish('【古诗穿越】网盘离线回源风控持续约 24h 未恢复，4 段成片（seg-01-v2/02/03/04）暂以 HTTPS 直链交付（见此前消息，直链长期有效）。可下载后手动放入网盘对应目录，或等风控解除我再补归档。重试已停止。')
        return 0

    archived, risk = [], False
    for seg, name, url, size in pending():
        r = subprocess.run(
            ['python3.11', str(S / 'offline_deliver.py'), '--url', url,
             '--save-path', f'{PAN}/{seg}/', '--name', name, '--size', str(size),
             '--timeout', '420', '--interval', '10'],
            capture_output=True, text=True, timeout=480)
        out = r.stdout + r.stderr
        if r.returncode == 0:
            archived.append(seg)
            print(f'[OK] {seg} archived')
        elif 'JSONDecodeError' in out or 'Expecting value' in out:
            risk = True
            print(f'[RISK] {seg} add_task 404 风控未恢复，停手不连打')
            break
        else:
            print(f'[FAIL] {seg} rc={r.returncode}: {out[-300:]}')

    state.update(last_run=time.strftime('%Y-%m-%d %H:%M:%S'), archived=archived, risk=risk)
    STATE.write_text(json.dumps(state, ensure_ascii=False))

    if not pending():
        finish('【古诗穿越】4 段缺失成片已全部补入百度网盘 ✅\nseg-01-v2/02/03/04 的 mp4 已离线回源入库，字节校验一致。\n目录 /wuhoo-assets/视频/gushi-chuanyue-20261224/\n至此 5 首古诗（含山行精修版）全部网盘配对归档完成。')
        return 0
    print(f'run {state["runs"]}: archived={archived} risk={risk} still_pending={[v[0] for v in pending()]}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
