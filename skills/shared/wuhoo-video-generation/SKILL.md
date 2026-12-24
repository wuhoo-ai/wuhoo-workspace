---
name: wuhoo-video-generation
description: "Use when 生成视频(漫剧/分镜/宣传片). Wan3.0/HappyWan via Token Plan."
version: 2.1.3
category: shared
tags: ["wuhoo"]
dependencies: "python3.11, httpx, pyyaml, pillow"
---

# Video Generation (Wan3.0-Video / HappyWan)

通过 Token Plan 的 DashScope 原生异步接口生成视频。两代 All-in-One 全能参考模型：
文生视频、图生视频（首帧/尾帧/首尾帧）、参考生视频（图/视频/音频自由组合）、
视频编辑与延长，按 `input.media` 的 type 与提示词意图路由。

- **wan3.0-video(-prime)**：最长 30s，30fps，MP4 (H.264)，另有文档/网页生视频（file/link）。
- **happywan(-prime)**：最长 **45s**，24fps，参考图上限 50 张（合计 70 份素材），
  `reference_task_type` 显式声明任务（auto/reference/edit/extend），`return_last_frame`
  返回尾帧供链式生成；prime 另支持 4K/HDR。**无 seed/prompt_extend 参数**。
- 原生音频：`audio=true` 默认开（含对白/BGM/音效），开关同价。
- 契约出处：references/wan3-api-contract.md + references/happywan-api-contract.md。

## Trigger

用户要求生成视频（漫剧分镜试产、故事视频、游戏宣传片、过场、动态立绘等），
或需要把静态关键帧变成动态镜头时激活。分镜提示词脚本的编写见姊妹技能
`~/wuhoo-workspace/skills/default/wuhoo-manju-storyboard`（GDD 故事线 → 分镜脚本）。

## 静态图轮播（slideshow）不走本技能

一条 10–12s 的「N 张图淡入淡出」展示视频（学校屏/展厅/活动回顾）用 ffmpeg 静帧轮播即可：零视频额度、时长可精确到 0.1s、无内容审核风险。**不要为几张成品图去跑 wan3.0**（贵且不可控）。xfade 时长公式（N×t−(N−1)×d）与完整命令见 `text-to-image` 技能的 `references/poster-text-overlay-slideshow.md`。

## 可用性事实（2026-12-24 更新，含当日零成本探针）

- Token Plan cn-beijing（`token-plan.cn-beijing.maas.aliyuncs.com`）实时 catalog（25模型）：
  含 `wan3.0-video` 与 **`happywan`**；未列 wan3.0-video-prime / happywan-prime。
- **wan3.0-video-prime 实际可调**（11-17 试产 task 26c944d4 实证）；catalog 滞后/不全，
  **模型可用性以实际提交为准**。
- **happywan 标准版可调**（12-24 零成本探针 task 4eaaefbb，duration=99 异步 FAILED
  「duration must be -1 or an integer from 2 to 45」，未生成不计费）；
  **happywan-prime 当日 HTTP 404 Model not exist**（与 wan prime 相反，真不可调；日后可能上架）。
- 零成本探针法：提交超范围 duration（happywan 用 99）→ 参数校验失败不计费，
  同时验证模型存在性与参数契约；模型不存在则提交即 404。
- 脚本默认 model=wan3.0-video-prime（guimei 主路线不变）；happywan 用 --model happywan 显式指定。
  prime 系被拒（模型不可用类错误，未计费）自动回退同族标准版（wan prime→wan3.0-video，
  happywan-prime→happywan），回退事件记录在 sidecar JSON。
  模型/Endpoint/Key 必须同地域，cn-beijing key 不能调国际站。

## Usage

```bash
S=~/wuhoo-workspace/skills/shared/wuhoo-video-generation/gen_video.py

# 文生视频（t2v）
python3.11 $S --prompt "月下屋顶，一只猫奔跑，远处城市霓虹闪烁，电影质感，运镜流畅" \
  --resolution 720P --duration 5 --ratio 16:9

# 首帧驱动（i2v）：关键帧图 → 动态镜头（漫剧主用法）
python3.11 $S --prompt "镜头缓慢推近，人物衣摆随风轻摆，烛光摇曳" \
  --image /path/keyframe.jpg --resolution 1080P --duration 5

# 首尾帧：两张关键帧之间补间
python3.11 $S --prompt "人物从坐姿缓缓起身" \
  --image first.jpg --last-frame last.jpg --duration 4

# 参考生视频（r2v）：角色/场景参考图锁一致性，prompt 用"图1/图2"指代
python3.11 $S --prompt "图1中的角色站在图2的场景里，拱手行礼，镜头固定" \
  --ref-image character.png --ref-image scene.jpg --duration 5

# 参考音频驱动（口型/节奏）：reference_image + reference_audio 组合
python3.11 $S --prompt "图1角色按音频1的台词说话，口型同步" \
  --ref-image character.png --ref-audio line.mp3

# HappyWan 45s 多镜头 t2v（更长叙事，无 prompt_extend 改写风险）
python3.11 $S --model happywan --prompt "$(cat storyboard.txt)" \
  --resolution 720P --duration 45 --ratio 16:9 --submit-only

# HappyWan 照片参考锁人物（r2v）：图1/图2=角色照片，prompt 按编号绑定
python3.11 $S --model happywan \
  --prompt "图1中的老师站在讲台讲课，图2中的学生举手回答，两人外貌服装全程保持与参考图一致" \
  --ref-image teacher.jpg --ref-image student.jpg \
  --reference-task-type reference --duration 45 --ratio 16:9 --return-last-frame

# HappyWan 视频编辑/延长（reference_video 必须公网 URL，不收本地 base64）
python3.11 $S --model happywan --prompt "将整个画面转换为水墨风格" \
  --ref-video https://public.example/v.mp4 --reference-task-type edit
python3.11 $S --model happywan --prompt "从视频1的结尾向后延长5秒，保持人物场景连贯" \
  --ref-video https://public.example/v.mp4 --reference-task-type extend --duration 5

# 长任务纪律：只提交拿 task_id，之后有界等待/独立进程续查
python3.11 $S --prompt "..." --image kf.jpg --submit-only
python3.11 $S --task-id <task_id> --output out.mp4   # 续查+下载（24h 内有效；--output 须与提交时一致，续查会合并提交 sidecar 的 model/parameters）
```

## Parameters

| 参数 | 默认 | 说明 |
|---|---|---|
| --prompt / -p | 必填(除 --task-id) | wan3.0 ≤20000 / happywan ≤25000 字符；参考模式用"图1/视频1/音频1"或"@图1"指代 media（按类型各自计数） |
| --model / -m | wan3.0-video-prime | wan3.0-video / happywan / happywan-prime；prime 系不可用自动回退同族标准版 |
| --image / -i | 无 | 首帧图（本地路径自动 base64；自动转 JPEG 压缩） |
| --last-frame | 无 | 尾帧图，与 --image 成对（也可单传尾帧） |
| --ref-image | 无，可重复 | 参考图：wan3.0 ≤10 张 / happywan ≤50 张 |
| --ref-video | 无，可重复 | 参考视频：wan3.0 ≤5 段总≤15s / happywan ≤10 段总≤45s（**happywan 必须公网 URL**） |
| --ref-audio | 无，可重复 | 参考音频：wan3.0 ≤5 段总≤15s / happywan ≤10 段总≤45s |
| --file / --link | 无 | 文档/网页生视频（**仅 wan3.0**；二选一；须公网 URL；prompt_extend 强制 true） |
| --resolution / -r | 720P | 480P / 720P / 1080P；4K 仅 happywan-prime（API 默认 1080P，本脚本为成本默认 720P） |
| --ratio | adaptive | adaptive / 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16（9:16 t2v 直传已实证）；UHD/DCI 仅 happywan 4K |
| --duration / -d | 5 | wan3.0 [2,30] / happywan [2,45] 整数；-1=智能时长；wan3.0 有视频输入时 输入+输出≤30s |
| --audio / --no-audio | audio=true | 原生音频开关，同价 |
| --prompt-extend / --no-prompt-extend | false | **仅 wan3.0**。精细分镜建议关（保意图）；file/link 强制 true；happywan 无此参数（传了忽略并提示） |
| --watermark | false | 水印 |
| --seed | 随机 | **仅 wan3.0** [0,2147483647]；同 seed 不保证逐帧一致；happywan 无此参数 |
| --reference-task-type | auto | **仅 happywan**：auto / reference / edit / extend；t2v/首尾帧必须 auto；edit 强制 adaptive+(-1)；extend 仅限 reference_video |
| --return-last-frame | false | **仅 happywan**：成功附尾帧 JPEG（无水印），脚本自动下载 <name>_lastframe.jpg，链式生成/跨段一致性用 |
| --output-format | mp4 | **仅 happywan**：mp4 / mov（4K 强制 mp4） |
| --dynamic-range | sdr | **仅 happywan**：sdr / hdr（hdr 仅 4K） |
| --output / -o | ~/.hermes/video_cache/<族前缀>_<ts>.mp4 | 输出路径；同目录落 <name>.json sidecar（task_id/参数/usage/回退/尾帧记录） |
| --max-wait | 1200 | 轮询上限秒数（15s 间隔）；长时长高分辨率可能 >5min |
| --submit-only | false | 只提交打印 task_id 即退出（长任务纪律） |
| --task-id | 无 | 跳过提交，续查已有任务并下载 |

## 素材组合铁律（客户端预检，违规不提交）

- t2v：仅 prompt，不带任何 media。
- first_frame/last_frame 与 reference_*/file/link **互斥**，不可混用。
- file 与 link 二选一（仅 wan3.0）；两者都可与 reference_image/video/audio 组合。
- reference_image/video/audio 之间自由组合。
- 首尾帧模式**不支持** driving_audio（wan2.7 的玩法）；要音频驱动改用
  reference_image + reference_audio 全模态参考模式。
- 视频编辑/延长：wan3.0 必含 reference_video + 提示词写明意图（延长须 ratio=adaptive）；
  happywan 用 --reference-task-type edit/extend 显式声明（edit 强制 ratio=adaptive+duration=-1；
  extend 仅限 reference_video，不可混图片/音频）。

## 输入素材限制

- 图像：JPEG/JPG/PNG(**不支持/不建议透明通道**)/BMP/WEBP（happywan 另收 HEIC/HEIF/TIFF/GIF）；
  单边 [240,8000]px；长宽比 ≤8:1；wan3.0 ≤20MB / happywan ≤30MB。
  脚本自动：RGBA→白底合成 RGB、超尺寸缩放、>4MB 或带 alpha 的 PNG→JPEG q85（防 WriteTimeout）。
- 视频：单边 [240,4096]px；wan3.0 单段 [1,15]s 总≤15s ≤100MB；
  happywan 单段 [2,45]s 总≤45s ≤200MB、24-60fps，**不收 base64，本地文件会被脚本拒绝，须公网 URL**。
- 音频：wan3.0 单段 [1,15]s 总≤15s；happywan 单段 [2,45]s 总≤45s；均 ≤15MB。
- 大视频/音频建议公网 URL 直传（本地 base64 体积膨胀 ~33%，写超时风险）。

## Pipeline: 故事线 → 分镜 → 视频（漫剧主产线，v2 路线）

主路线（用户 11-18 拍板）：**多镜头 t2v 直出**——GDD 章节 → 分镜提示词（角色文本锁定+
一致性声明+时间戳分镜）→ 本技能 t2v 一次生成 ≤30s 多镜头叙事（原生台词/BGM/音效）。
分镜提示词编写见 `~/wuhoo-workspace/skills/default/wuhoo-manju-storyboard`（v2.0.0）。
实证：ch01 六镜 30s/720P/9:16 prime ≈3min17s（task 0f7534fe）。

可选分支 i2v（用户批准首帧时）：
1. 首帧优先=权威母图程序化竖裁（零重绘）；t2i 新出关键帧仅用于无母图角色，
   布局硬约束服从度低（wan2.7 三连败实证），留 3-5 次迭代预算。
2. 关键帧作 first_frame 输入本技能；prompt 只写运动与声音。
3. 镜头拼接 ffmpeg concat；验收=人工审核终闸（用户）+ sidecar/帧差辅助指标。
产物配对入库走 wuhoo-netdisk 技能（网盘媒体+prompt.md，git 只留文本）。

HappyWan 分支（非 guimei 项目）：
- **45s 多镜头 t2v 直出**：需要更长叙事（超过 wan3.0 的 30s 上限）时用
  `--model happywan --duration 45`，一次成片；提示词原样提交，无 prompt_extend 改写风险。
- **照片参考锁人物 r2v**：用户提供真人照片、要求锁住长相衣着的项目（如古诗穿越教育
  视频）用 `--model happywan --reference-task-type reference`，`--ref-image` 的传入
  顺序即「图1/图2」，prompt 按编号绑定角色与场景；分镜写法见 wuhoo-manju-storyboard
  照片参考分支。
- guimei 主路线不变：仍是 wan3.0 t2v 文本锁定（用户 11-18 拍板），HappyWan 只用于
  上述新场景，不替换主产线。

## API Details

- 提交：POST {base}/api/v1/services/aigc/video-generation/video-synthesis
  Headers：Authorization: Bearer TOKEN_PLAN_API_KEY（~/.hermes/.env）、
  Content-Type: application/json、**X-DashScope-Async: enable（必选，缺了报
  "current user api does not support synchronous calls"）**
- 查询：GET {base}/api/v1/tasks/{task_id}，建议 15s 间隔，查询 RPS 上限 20。
- 状态机：PENDING → RUNNING → SUCCEEDED / FAILED / CANCELED / UNKNOWN。
- task_id 与 video_url 均 **24h 有效**；成功后立即下载转存；**勿重复创建任务**。
- 成功响应：output.video_url + usage{video_count=1, duration, fps=30, SR, ratio}。
- base_url 发现：config.yaml 扫 token-plan（fallback_model/llm/auxiliary.vision/custom_providers），
  剥掉 /compatible-mode/v1 或 /v1 后缀得 DashScope 根；env TOKEN_PLAN_BASE_URL 可覆盖。
- 完整契约与出处：references/wan3-api-contract.md。

## 计价参考（预算用）

### wan3.0-video(-prime)

- QwenCloud 国际站 prime 公示价：480P $0.068/s、720P $0.14/s、1080P $0.28/s。
  5s 720P ≈ $0.70 等值；5s 1080P ≈ $1.40 等值。
- Token Plan cn-beijing 按套餐 Credits 计，audio 开关同价；duration 越长越贵，
  试产先用 5s/720P 验证方向再上强度。并发 10、异步队列 500、RPM 300（国际站公示）。

### HappyWan（百炼公示价，cn-beijing）

| 分辨率 | 视频输入 | 视频生成（输出） |
|---|---|---|
| 480P | ¥0.3/s | ¥0.3/s |
| 720P | ¥0.6/s | ¥0.6/s |
| 1080P | ¥1.2/s | ¥1.2/s |

- 输入视频与输出视频**分别按秒计费**，价格由**输出分辨率**决定——edit/extend 带参考
  视频时输入时长也计费，预算要按「输入+输出」两份时长算；失败任务不收费；无免费额度。
- Token Plan 按套餐 Credits 计，首发活动「低至5折」（以实际账单为准）。
- 预算速算（纯输出，45s 满时长）：720P = ¥27/条；1080P = ¥54/条；480P = ¥13.5/条。
- 限流：**并发 5、排队 500**（开发者社区文章公示；勿与 wan3.0 国际站并发 10 混淆）。

## Pitfalls

- **PNG 透明通道不支持**：首帧带 alpha 会被拒或出黑底；脚本自动白底合成（guimei 白底惯例）。
- **大 PNG base64 写超时**：4.2MB PNG→5.6MB base64 曾致 httpx.WriteTimeout；
  脚本 >4MB 自动转 JPEG q85，勿手工传大 PNG。
- **ratio 文档分歧已实证**：API 参考表列 adaptive/21:9/16:9/4:3/1:1，使用指南另列 3:4/9:16；
  **t2v 直传 9:16 实测被接受**（11-18 task 0f7534fe，30s 多镜头出片 9:16）；
  i2v 用 adaptive+竖构图首帧同样输出 9:16。脚本 choices 已含 3:4/9:16。
- **prompt_extend 会改写意图**：精细分镜脚本默认关；只有 file/link 模式强制 true。
- **同 seed 不逐帧确定**：复现靠 sidecar 记录参数+原片归档，不靠 seed 玄学。
- **模型可用性随区域/时间变，以实际提交为准**：prime 在 cn-beijing catalog 未列但实测可调
  （11-17 试产实证）；catalog 滞后不代表不可用。被拒时自动回退标准版，能力对齐只是慢，
  别把回退当失败。
- **续查轮询连接瞬断会杀进程（v2.1.2 已修）**：`poll_task` 原先裸调 `httpx.get`，一次
  `RemoteProtocolError: Server disconnected without sending a response` 直接崩溃退出
  （12-24 seg-01-v2 续查#2/#3 各等 4–7 分钟后崩掉，任务其实仍在跑）。v2.1.2 起 `httpx.HTTPError`
  按 15s 间隔重试、连续 10 次才放弃；续查#4 实证轮询瞬断自愈并取片。看到 `poll net error` 属正常重试。
- **token-plan 配额耗尽 = 异步 FAILED 终态（12-24 实证）**：task 先去 PENDING 排队，续查到某次
  直接 `Task FAILED: Your token-plan 1-month quota has been exhausted. The quota will reset at
  <UTC 时间>.`（例：12-24 16:00 UTC = 12-25 00:00 CST）。FAILED 不可续查（不是 429、不会自动恢复），
  未生成不计费；收到后记 reset 时间（换算 CST）进 report/comment，挂到 reset 之后再**重新提交新任务**。
  旁证：配额见底时同一批 4 个并行任务里先提交的仍能出片、后提交的 PENDING 后 FAILED——配额不是硬闸，
  按实际 FAILED 消息为准。注意 `poll_task` FAILED 分支不回写 sidecar 的 status，需手工补记 FAILED。
- **24h 双有效期**：task_id 过期查不到（UNKNOWN），video_url 过期下载 404；
  提交后当天必须完成下载归档。
- **--task-id 续查的 sidecar 曾记成续查 CLI 默认值（v2.1.1 已修）**：续查不带 `--model` 时，
  sidecar 的 model_requested/model_used 会写成默认 wan3.0-video-prime、prompt=null、parameters={}，
  与实际提交不符（12-24 seg-01 task 194bb551 实证：实际 happywan 45s/24fps）。v2.1.1 起
  `--submit-only` 先把提交事实落 `<output>.json` 提交 sidecar，`--task-id` 续查同 task_id 且
  **`--output` 与提交时一致**才合并；找不到匹配 sidecar 时 stderr 提示并回退旧行为。
  旧 sidecar 的人工判读依据：提交 stdout 的 `model_used=` 与 usage（happywan fps=24/时长≤45，
  wan3.0 fps=30/时长≤30），修正后加 note 留痕。
- **happywan 无 seed/prompt_extend 参数**：脚本传了会忽略并提示；提示词原样提交，
  无智能改写风险（精细分镜反而更忠实，不需要像 wan3.0 那样显式关 prompt_extend）。
- **happywan 不收本地视频 base64**：本地 --ref-video 会被脚本直接拒绝；reference_video
  必须公网 HTTP(S)/OSS URL——先把视频转成公网链接再提交。
- **happywan 无 file/link 输入**：文档/网页生视频是 wan3.0 专属能力；happywan 要用
  文档素材需先自行提炼成提示词或参考图。
- **4K/HDR/UHD/DCI 仅 happywan-prime**：标准版传 4K 会报错（脚本已预检拦截）；
  prime 当前不可调时只能用 480P/720P/1080P + sdr。
- **reference_task_type 门禁**：t2v/首尾帧必须 auto；edit 强制 ratio=adaptive+duration=-1；
  extend 仅限 reference_video、不可混图片/音频（脚本预检，违规不提交）。
- **happywan-prime 12-24 在 cn-beijing HTTP 404 真不可调**：与 wan prime「catalog 未列
  但可调」相反，别把两族 prime 的可用性混为一谈；可用性以实际提交为准；零成本探针=
  提交 duration=99 触发参数校验失败（不生成不计费），模型不存在则提交即 404。
- **happywan 硬限额与 wan3.0 不同**：24fps（非 30）、duration [2,45]、参考图 ≤50 张
  合计 ≤70 份素材、参考视频/音频总 ≤45s；照搬 wan3.0 的参数组合会被拒。
- **return_last_frame=true 成功附无水印 JPEG 尾帧**：脚本自动下载 <name>_lastframe.jpg，
  供链式生成/跨段一致性用（下一段作首帧或参考图，24h 有效期内取回）。
- **happyhorse catalog 未列但端点仍可调（11-20 实测修正旧"已退役"表述）**：token-plan
  cn-beijing catalog（23 模型）不列 happyhorse-*，模型详情端点报 Model not exist，但原生
  video-synthesis 端点实际接受 model=happyhorse-1.1-t2v（探针 task 2ea564f0，HTTP 200 入队，
  与 prime 同款"catalog 滞后、以实际提交为准"）。**硬上限 duration [3,15]s**（超范围异步
  FAILED："duration must be between 3 and 15 seconds"，0.2s 内失败未生成不计费），24fps，
  有声但无 audio 开关，官方 t2v 参数表仅 resolution/ratio/duration/watermark/seed（无
  prompt_extend/audio），watermark 默认 true 须显式关，ratio 含 9:16。**无法承载 30s 多镜头
  直出主路线**（时长腰斩+无多镜头时间戳叙事+prompt_extend 不可控=忠实性风险），不能对标
  wan3.0（2-30s/30fps/多镜头/声音开关/全能参考）。本技能 --model choices 仅 wan3.0-*，
  跑 happyhorse 需改白名单+按模型分参数契约+duration 钳 [3,15]，不建议为它改主路线。
  happyhorse-1.2/2.0 不存在（404）。旧 v1.x 技能归档 ~/.hermes/skills/.archive/video-generation。
  评估留证：guimei manju/2026-11-20-happyhorse-eval.md。
  12-24 补记：HappyWan(happywan) 是 HappyHorse+Wan 合体新一代（45s/全模态参考/编辑延长），
  见 references/happywan-api-contract.md；happyhorse-1.1-t2v 为上一代单镜 15s 模型，勿混淆。

## Error Handling

- 提交非 200：打印 HTTP 状态+响应体；prime 模型不可用类错误自动回退 wan3.0-video 重试一次。
- 任务 FAILED：打印 output.message；内容审核类失败改提示词，不要原样重试烧钱。
- 轮询超时：打印 task_id，用 --task-id 续查（勿重新提交）。**worker 在 --max-wait 到点退出 ≠ 任务失败**——任务服务端仍 RUNNING；跨会话接手前先 `ps` 查有无正在轮询的进程（避免双下载冲突），无则用同一 task_id 续查下载（24h 内有效），绝不重新提交烧配额/产生重复 task。
- 下载失败：3 次指数退避重试（此时 Credits 已花，绝不轻易放弃）。

## References

- `references/wan3-api-contract.md` — wan3.0-video(-prime) 完整 API 契约：提交/查询、
  参数与素材限额、官方出处链接（v2.0.0 重写的事实依据）。
- `references/happywan-api-contract.md` — HappyWan 完整 API 契约（2026-12-24 核验）：
  按模型分参数、素材组合规则、计价限流、与 wan3.0 差异速查、12-24 零成本探针证据
  （task 4eaaefbb / happywan-prime 404）与官方出处链接。

## Changelog

- v2.1.3 (2026-12-24): Pitfall 补录——token-plan 月度配额耗尽的异步 FAILED 表现（PENDING→FAILED
  「1-month quota has been exhausted, reset at 12-24 16:00 UTC」、终态须 resubmit、不计费、
  sidecar 不回写 FAILED）；seg-04 实证（task c6f9d051）。
- v2.1.2 (2026-12-24): poll_task 网络瞬断容错——`httpx.HTTPError` 重试 15s、连续 10 次才放弃；
  新增 TestPollRetry 2 测试（38 过）；Pitfalls 补录。实证：seg-01-v2 续查#2/#3 被
  RemoteProtocolError 杀掉（各 4–7 分钟等待报废）、#4 自愈并 SUCCEEDED 取片。
- v2.1.1 (2026-12-24): 续查 sidecar 修正——`--submit-only` 写提交 sidecar（write_submit_sidecar），
  `--task-id` 续查同 task_id 合并 model/parameters/prompt（load_prev_sidecar），消除「续查默认值
  冒充提交参数」；新增 TestResumeSidecarMerge 3 测试（36 过）；Pitfalls 补录。实证：seg-01
  task 194bb551 续查 sidecar 曾写 wan3.0-video-prime/parameters={}（实际 happywan 45s/24fps）。
- v2.1.0 (2026-12-24): HappyWan 支持——按模型分参数契约（duration[2,45]/
  reference_task_type/return_last_frame/output_format/dynamic_range/4K-HDR 门禁）、
  edit/extend 与素材限额预检、本地视频 base64 拒绝、回退链泛化（happywan-prime→happywan）、
  尾帧自动下载；新增 14 测试共 33 过；happywan-api-contract.md 入库；
  12-24 零成本探针实证 happywan 可调（task 4eaaefbb）、happywan-prime 404。
- v2.0.0 (2026-11-17): Wan3.0-Video(-Prime) 全面重写。新增首尾帧/全模态参考/文件网页模式、
  原生音频、智能时长、submit-only/task-id 续查、sidecar JSON 留证、prime→标准版自动回退、
  图像自动预处理（alpha/尺寸/压缩）、素材组合客户端预检。移除 happyhorse（catalog 已退役）。
  修复 v1 get_config() env_vars 先用后定义的 NameError 隐患。
  依据：官方 API 参考 + Token Plan 产品动态 + cn-beijing 实时 catalog（references 有出处）。
- v1.x: HappyHorse t2v/i2v/r2v（已退役，归档于 ~/.hermes/skills/.archive/video-generation）。