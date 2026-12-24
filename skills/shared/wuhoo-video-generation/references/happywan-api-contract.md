# HappyWan 视频生成 API 契约（2026-12-24 核验）

出处（当日抓取）：
- 官方 API 参考：https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference （页面更新 2026-12-16）
- 使用指南：https://help.aliyun.com/zh/model-studio/happywan-guide （页面更新 2026-12-21）
- Prompt 指南：https://help.aliyun.com/zh/model-studio/happywan-video-generation-prompt-guide （页面更新 2026-12-10）
- 计价/限流（开发者社区官方号文章）：https://developer.aliyun.com/article/1795452
- cn-beijing 实时 catalog：GET https://token-plan.cn-beijing.maas.aliyuncs.com/compatible-mode/v1/models
  （25 模型，**含 happywan**；快照见当日会话）

背景：HappyWan = HappyHorse + Wan 合体的新一代 All-in-One 视频模型（官方社区文章表述），
取代旧 happyhorse-1.1-t2v 单镜 15s 定位。旧 happyhorse 评估见
~/wuhoo-workspace/games/guimei/manju/2026-11-20-happyhorse-eval.md（勿混淆两代模型）。

## 模型与地域

| model id | 定位 | Token Plan cn-beijing（12-24 零成本探针实证） |
|---|---|---|
| happywan | 标准版 | **catalog 已列 + 端点可调**（探针 task 4eaaefbb-1216-4196-a9b7-b23512f36e71，HTTP 200 入队，duration=99 异步 FAILED「duration must be -1 or an integer from 2 to 45」，0 计费） |
| happywan-prime | 优速版，能力对齐标准版 + 4K/HDR | **HTTP 404 Model not exist**（当日不可调；与 wan3.0-video-prime「catalog 未列但可调」相反——以实际提交为准，日后可能上架） |
| happywan-prime-us | 优速版（美国地域） | cn-beijing 未测；模型/Endpoint/Key 必须同地域 |

探针方法（零成本）：提交 duration=99（超 [2,45] 范围）→ 参数校验异步 FAILED，不生成不计费；
模型不存在则提交即 HTTP 404。沿用 11-20 happyhorse 评估同款手法。

铁律：模型、Endpoint URL、API Key、业务空间必须同地域。
Endpoint 为业务空间专属域名 {WorkspaceId}.{region}.maas.aliyuncs.com（Token Plan 场景
WorkspaceId 段即 token-plan），**不支持 dashscope.aliyuncs.com 公共域名**。

## 提交任务

POST https://{WorkspaceId}.cn-beijing.maas.aliyuncs.com/api/v1/services/aigc/video-generation/video-synthesis

Headers（全部必选）：
- Content-Type: application/json
- Authorization: Bearer <API_KEY>
- X-DashScope-Async: enable（缺失报 "current user api does not support synchronous calls"）

Body：
- model（必选）：happywan | happywan-prime | happywan-prime-us
- input（必选）：prompt 与 media 必填其一
  - prompt：≤25000 字符（汉字/字母各计 1），超出自动截断；中英文。
    参考模式下用「图1」「视频1」「音频1」或「@图1」「@Image1」指代 media 中对应顺序素材；
    图/视频/音频分别各自计数。
  - media：[{type, url}]，type 见下表。
- parameters（可选）：见下表。

### media type 与限额

| type | 数量上限 | 限额 |
|---|---|---|
| first_frame | 1 | 严格作为视频第一帧 |
| last_frame | 1 | 严格作为视频最后一帧 |
| reference_image | 50 | 单张 ≤30MB；图像规格见下 |
| reference_video | 10 | 单段 [2,45]s，总 ≤45s；单边 [240,4096]px；24-60fps（支持 VFR）；单文件 ≤200MB；**不支持 base64，必须公网 URL/OSS 临时 URL** |
| reference_audio | 10 | 单段 [2,45]s，总 ≤45s；≤15MB；wav/mp3 |

合计最多 70 份参考素材（50 图 + 10 视频 + 10 音频）。
图像规格：JPEG/JPG/PNG（不建议透明图）/BMP/WEBP/HEIC/HEIF/TIFF/GIF（GIF 作首尾帧仅取第一帧）；
单边 [240,8000]px；长宽比 ≤8:1；≤30MB；大文件勿用 base64。
**无 file/link 类型**（文档/网页生视频是 wan3.0 专属能力）。

### 素材组合规则（官方「素材组合」节，违规报错）

- 文生视频：仅 prompt，不传 media。
- first_frame/last_frame 与 reference_image/reference_video/reference_audio 互斥。
- reference_image/reference_video/reference_audio 之间自由组合。
- 视频编辑（edit）：必含 reference_video，可配 reference_image/audio；prompt 写编辑意图。
- 视频延长（extend）：**仅限 reference_video**，不可混入图片/音频；prompt 写延长方向。

### parameters

| 参数 | 类型 | 默认 | 取值/说明 |
|---|---|---|---|
| reference_task_type | string | auto | auto / reference / edit / extend。**t2v 与首尾帧 i2v 必须 auto**；edit 强制 ratio=adaptive + duration=-1；extend 强制 ratio=adaptive |
| resolution | string | 1080P | 480P / 720P / 1080P / 4K（**4K 仅 happywan-prime**，10bit H.265/HEVC） |
| dynamic_range | string | sdr | sdr / hdr（**hdr 仅 4K 时可选**） |
| ratio | string | adaptive | adaptive / 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 / UHD / DCI（UHD/DCI 仅 4K；edit/extend 必须 adaptive） |
| duration | integer | -1 | [2,45] 整数；-1=智能时长（模型按 prompt/素材定，输出仍 [2,45]）。edit 必须 -1（输出可非整数秒，约短 0.2s）。extend：单向=新增片段时长；双向=原片+新增总时长 |
| audio | boolean | true | 输出是否含声音（对白/BGM/音效原生生成）；开关同价 |
| return_last_frame | boolean | false | true 时成功响应附 last_frame_url（JPEG 尾帧，无水印，与视频同分辨率）——链式生成/跨段一致性利器 |
| output_format | string | mp4 | mp4 / mov（4K 强制 mp4） |
| watermark | boolean | false | 是否加水印 |

**无 seed、无 prompt_extend 参数**（与 wan3.0 的关键差异；提示词原样提交，不会被智能改写）。

### 查询与状态机

GET https://{WorkspaceId}.cn-beijing.maas.aliyuncs.com/api/v1/tasks/{task_id}
- PENDING → RUNNING → SUCCEEDED / FAILED / CANCELED / UNKNOWN；建议 15s 间隔，查询 RPS 20。
- task_id 与 video_url 均 **24h 有效**；成功后立即下载转存；勿重复创建任务。
- 成功响应：output.video_url（+last_frame_url 若开启）+ usage{video_count=1,
  duration=输入+输出总时长, input_video_duration, output_video_duration, fps=24, SR,
  dynamic_range, ratio, model}。
- ratio=adaptive 或 edit/extend 时 usage.ratio 可能返回非枚举比例（如 1259:540）。

## 计价与限流（百炼公示价，cn-beijing）

| 分辨率 | 视频输入 | 视频生成（输出） |
|---|---|---|
| 480P | ¥0.3/s | ¥0.3/s |
| 720P | ¥0.6/s | ¥0.6/s |
| 1080P | ¥1.2/s | ¥1.2/s |

- 输入视频与输出视频分别按秒计费，价格由**输出分辨率**决定；失败任务不收费；无免费额度。
- Token Plan 按套餐 Credits 计，首发活动「低至5折」（以实际账单为准）。
- 预算速算：45s 720P = ¥27/条；45s 1080P = ¥54/条；45s 480P = ¥13.5/条。
- 限流：并发 5、排队 500（开发者社区文章公示；wan3.0 国际站为并发 10，勿混）。

## 与 wan3.0 的差异速查（选型用）

| 维度 | wan3.0-video(-prime) | happywan(-prime) |
|---|---|---|
| 最长时长 | 30s | **45s** |
| 帧率 | 30fps | 24fps |
| 参考图上限 | 10 张 | **50 张**（视频/音频各 10，合计 70） |
| 参考视频/音频总时长 | ≤15s | ≤45s |
| 文档/网页生视频 | 支持（file/link） | 不支持 |
| 视频编辑/延长 | 支持（提示词意图路由） | 支持（**reference_task_type 显式声明**，时段级编辑） |
| seed / prompt_extend | 有 | **无** |
| 尾帧返回 | 无 | return_last_frame=true |
| 4K/HDR | 无 | prime 支持 |
| 本地视频 base64 | 允许 | **拒绝（必须公网 URL）** |
| 多镜头时间戳叙事 | 支持（≤30s） | 支持（≤45s，官方 45s 多镜头案例实证） |
| cn-beijing 可用性 | prime 可调（catalog 未列） | 标准版可调，prime 404（12-24） |

## Prompt 指南要点（官方 happywan-video-generation-prompt-guide）

- 高级公式：**概要 + 参考素材绑定 + 整体设定 + 分镜设计**。
  - 概要：一句话写清视频类型、核心事件、整体调性。
  - 参考绑定：每份素材对应对象 + 参考内容 + 适用镜头；写明沿用/调整/排除
    （「外貌与发型参考@图1，不参考原图的服装和背景」）。
  - 整体设定 = 场景 + 主体（身份/外观/服装/道具/音色）+ 美学（光线/色彩/材质）+ 全局控制
    （音乐/镜头要求/排除项/跨镜头一致性）。
  - 分镜设计 = 主体 + 动作事件 + 镜头控制（景别/角度/运镜/切镜衔接）+ 声音。
- 素材引用：@图1/@视频1/@音频1（或 @Image1/@Video1/@Audio1），按类型各自从 1 编号。
- 时间戳：精确到 0.1s（00:00.0–00:03.1）；连续区间首尾衔接；每段时长要容纳动作和台词
  （内容过多会压缩动作/加快语速/遗漏台词）。
- 台词：写原句 + 角色 + 声线 + 语种，台词用「」包裹；重要台词注明「语速舒缓，句间稍作停顿，
  清晰说完台词」防漏读吞字。
- 负向提示：具体写排除什么 + 保留什么（「不要配乐，保留雨声和脚步声」）。
- 一致性：固定角色称呼 + 外观绑定 + 道具归属（「红色围巾全片由女孩佩戴，直到结尾都不摘下」）；
  空间用固定参照物描述位置朝向，跨镜承接上一状态。
- 人物参考图建议：大面积人脸占比；多视图避免局部信息冲突；比例异常可提供多人比例对比图。
- 官方提示词优化 skill：happywan-pe（npx --yes skills@latest add "https://www.happywan.cn/"
  --skill happywan-pe）；白模预演 skill：happywan-clay-render。