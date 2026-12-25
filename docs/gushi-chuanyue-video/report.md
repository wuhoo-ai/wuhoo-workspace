# T4 收尾报告 — 古诗穿越教育视频立项 + HappyWan 技能升级

日期：2026-12-24 ｜ 任务卡：t_87e4959d（T4，父卡 T1=t_a3c724a3 / T2=t_32d843a1 / T3=t_08dab000）
工作目录：/home/admin/wuhoo-workspace（分支 hermes-agent）

本报告即续点：每完成一步追加结果，后续运行从「归档与留档结果」节的空缺处继续。

---

## T10 收尾总结（2026-12-25 02:29 CST，任务卡 t_6eb0bf45，全链收口）

> 生产侧 5 段全部完成且本地验收 PASS；归档侧 seg-01原版+seg-05 完整入库，seg-01-v2/02/03/04 成片 mp4
> 因百度 cloud_dl 写接口风控待回源（cron 自动重试 + 直链即交付）。微信总结推送被 iLink session not ready
> 外部阻断（需用户重新配对），详见「七、遗留事项」。本节为 T10 终稿汇总。

### 一、全量核验（验收①，PASS）
`python3.11 docs/gushi-chuanyue-video/verify.py` → **总计 120 项检查：PASS 120，FAIL 0；结论：全 PASS；exit=0**（本 run 01:5x 新鲜实测；T5b 客观逻辑公理扩项 93→120）。

### 二、5 段终版产物汇总（验收②④，PASS）

| 段/诗 | 作者 | task_id | 分辨率/画幅 | usage 费用等值 | 本地成片（字节） | 网盘子目录 |
|---|---|---|---|---|---|---|
| seg-01-v2《山行》精修终版 | 唐·杜牧 | b7f684da-2260-4c04-baee-a1b10571f975 | 720P/16:9 | 45.0s×¥0.6/s=¥27 | out/seg-01-v2.mp4（39,375,666） | seg-01-v2/（mp4待回源） |
| seg-02《望天门山》 | 唐·李白 | 5423cf92-d924-4362-9645-7b7e29d110e2 | 720P/16:9 | ¥27 | out/seg-02.mp4（44,625,743） | seg-02/（mp4待回源） |
| seg-03《饮湖上初晴后雨》 | 宋·苏轼 | 79cc87f8-b155-42ac-92b1-94ecdb5b0fa0 | 720P/16:9 | ¥27 | out/seg-03.mp4（43,528,421） | seg-03/（mp4待回源） |
| seg-04《望洞庭》 | 唐·刘禹锡 | 388c098b-9418-46c1-8311-9a8934f72942 | 720P/16:9 | ¥27 | out/seg-04.mp4（39,812,918） | seg-04/（mp4待回源） |
| seg-05《夜书所见》 | 宋·叶绍翁 | 16343297-f1f9-4ad2-85e5-2862b2bf6bbf | 720P/16:9 | ¥27 | out/seg-05.mp4（43,445,617） | seg-05/（✅完整入库） |
| seg-01《山行》原版（对比留存，非交付） | 唐·杜牧 | 194bb551-fcd5-4858-8665-e9bd8b9cc368 | 720P/16:9 | ¥27 | out/seg-01.mp4（43,872,808） | seg-01/（✅完整入库） |

- 模型统一 happywan 标准版（reference_task_type=reference，student.jpg 唯一@图1 照片锁人物，老师文本锁定）；audio=true / watermark=false / return_last_frame=true / fps=24 / sdr。各 sidecar JSON 齐全（out/seg-0X.json，model_used=happywan、usage output_video_duration=45.0/input=0.0 一致）。
- seg-04 旧 task c6f9d051 配额耗尽 FAILED 作废（未计费），00:09 重提 388c098b 成功。
- **总费用**：6 次成功生成 × 45s × 720P ¥0.6/s = **¥27/段等值，合计 ≈¥162**（交付 5 段 ≈¥135；山行原版为对比留存）。Token Plan 按套餐 Credits 计（首发低至 5 折），以实际账单为准；失败任务不计费。

### 三、ffprobe 汇总表（验收②，本 run 新鲜实测，全 PASS）

| 成片 | 时长(s) | 分辨率 | 视频编码 | 音频流 | 字节 |
|---|---|---|---|---|---|
| seg-01-v2.mp4 | 45.041667 | 1280×720 | h264 | aac ✓ | 39,375,666 |
| seg-02.mp4 | 45.041667 | 1280×720 | h264 | aac ✓ | 44,625,743 |
| seg-03.mp4 | 45.041667 | 1280×720 | h264 | aac ✓ | 43,528,421 |
| seg-04.mp4 | 45.041667 | 1280×720 | h264 | aac ✓ | 39,812,918 |
| seg-05.mp4 | 45.041667 | 1280×720 | h264 | aac ✓ | 43,445,617 |

5 段统一 45.04s（∈[43,47]）/1280×720（短边720=720P）/h264+aac（含音频流）。

### 四、网盘归档与分享（验收③）
- 网盘根 `/wuhoo-assets/视频/gushi-chuanyue-20261224/`（6 子目录）。**总目录永久分享（私密，提取码 gs26）**：https://pan.baidu.com/s/1L1qp2uVObTLZIVtt56CQGg?pwd=gs26 （shareID 49581679401，本 run share set + share list 验证）。
- 逐段 ls 实测（01:55）：seg-01原版 ✅ 4 文件（mp4 41.84MB）；seg-05 ✅ 4 文件（mp4 41.43MB，md5 a4706749… 双向一致）；seg-01-v2/02/03/04 ⏳ 各 3 小文件（prompt.md/json/尾帧）已入库，**成片 mp4 待回源**（cloud_dl 写接口风控 404）。
- **4 段降级直链（01:55 HEAD 全部 HTTP/2 200，content-length 与本地字节逐字一致）=「直链即交付」合格交付**（wuhoo-netdisk 持久风控条款 + T9 台账索引备注2「无需阻塞」）：
  - seg-01-v2 https://wuhoo.shanavasa.click/media-temp/1698b95a8a5843dcb97f0871ad28e03d/seg-01-v2.mp4 (39375666)
  - seg-02 https://wuhoo.shanavasa.click/media-temp/473ca15968f005b8c53f062f92183c91/seg-02.mp4 (44625743)
  - seg-03 https://wuhoo.shanavasa.click/media-temp/613ce1bc40f9f2f8077b8ba5ec53772f/seg-03.mp4 (43528421)
  - seg-04 https://wuhoo.shanavasa.click/media-temp/c17ebdb294dd4d8ab3d1c383ac8a2aaf/seg-04.mp4 (39812918)
- **自动补归档 cron `69b38caa39b1`**（enabled，每30min，no_agent，~/.hermes/scripts/gushi_pan_retry.sh→retry_pan_archive.py）：meta 字节查重防重复 / add_task 404 即停手不连打 / 全部入库写 DONE+微信通知 / repeat 上限 48（≈24h）后降级直链自停。本 run 01:56 tick 实测 state runs=3 / last_run 01:56:24 / risk=true / archived=[] / still_pending=[seg-01-v2,02,03,04]，next 02:26:37。风控解除后自动补入并微信通知。

### 五、审核结论（人工审核=唯一终闸）
- seg-01 原版（194bb551）经用户审看指出两处客观逻辑错误：①「主角课堂坐姿方向和其他同学不一样」②「视频末尾出现了两位古代诗人」。用户指示精修+客观元素限制+自查通过后批量。
- T5b 注入「客观逻辑公理」五条（课堂空间朝向/机位连续/诗人唯一单人实例/时空闭环/人物数量）+ seg-05 村童特例，诗文/时间戳/台词一字未动；重产 seg-01-v2（b7f684da）为精修终版。用户批准批量 seg-02-05（分辨率按默认 720P）。5 段 verify 120/120 全 PASS（含五公理断言）。
- **最终人工审核（用户）待交付后审看**，焦点：人物与照片一致/师生不共脸/现代服装全程不变/诗文逐字无漏读/穿越场景古风写实/6镜节奏/课堂朝向一致/诗人唯一/片尾无古代人物。seg-01 以精修版 v2 为交付准（原版仅对比）。

### 六、留档与同步（验收⑤⑥⑧）
- **git（⑤）**：文本产物 commit + push origin hermes-agent（照片/成片绝不进 git，.gitignore 排除 out//assets照片/*.mp4）；commit hash 见 git log（两段式避免自指循环）。
- **MemPalace（⑥）**：check_duplicate(0.9) 返回 is_duplicate=true（c0a768c4 立项 0.913 / 7f9aebc7 建卡 0.902）→ 按协议「实质更新」路径 **update_drawer 43de6235**（wing=project-wuhoo-workspace，room=decision；原 00:50 交付收口 drawer 升级为 T10 最终完成态，含项目路径/5段task_id/网盘目录+分享/总费用/技能版本/cron/直链）；search「T10收尾 shareID 49581679401 gs26」回验 **top 1**（bm25 10.527）。wing 判定：本项目非 guimei，沿用既有 6 条古诗穿越 drawer 的 project-wuhoo-workspace 簇（一致性利检索）。
- **技能同步（⑧）**：wuhoo-manju-storyboard frontmatter version 2.2.0→**2.2.1**（修正版本号滞后：changelog/客观逻辑公理内容/commit 3e69b88 均已 v2.2.1，仅 frontmatter 未 bump）；`bash scripts/sync_skills_to_publish.sh wuhoo-manju-storyboard` →「sync wuhoo-manju-storyboard (default/)」+「publish repo pushed」，**wuhoo-skills publish commit `2c66d2c`**（explicit arg 绕过默认白名单，脚本 line20-21）。
- 技能版本：wuhoo-video-generation v2.1.3 / wuhoo-manju-storyboard v2.2.1 / wuhoo-netdisk v1.2.1。

### 七、遗留事项清单
1. **微信总结推送（验收⑦）— 外部阻断，待用户重新配对**：`hermes send --to weixin:o9cq804F… --file scratch/gushi_t10_wechat.txt` 本 run ×2 均失败 `iLink sendmessage session not ready: ret=-2 prepare failed — the user must send the bot a message first (or re-pair)`；gateway 日志自 00:59 持续同错（00:59/01:01/01:06/02:00）。gateway ✓running 但 iLink 发送会话需用户先给 bot 发一条消息（或重新配对）才就绪——微信 iLink 平台约束，无 agent 侧修复手段。总结短消息已备好（/home/admin/.hermes/cache/scratch/gushi_t10_wechat.txt：分享链接+5段清单+总费用+遗留+4直链）；用户重新配对后重发即可（或 cron 补归档完成时自动微信通知）。**本卡据此 kanban_block(needs_input)**。
2. **4 段成片 mp4 待回源入库**（seg-01-v2/02/03/04）：cloud_dl 写接口风控 404，cron 69b38caa39b1 每30min 自动续试（风控解除即补入并微信通知，≈24h 上限后降级直链自停）；4 直链 HEAD200 字节核验一致=合格交付。无需人工重产/重传。
3. **旧布点清理（待确认）**：seg-05 旧布点 2441ea8b/6342dfbb、seg-04 本卡旧布点 079c382b 冗余（cron 用 c17ebdb2），待用户确认后清理；cron 4 段布点（1698b95a/473ca159/613ce1bc/c17ebdb2）须保留至补归档完成。本卡不删（避免审批闸 + 保留 cron 回源）。
4. **最终人工审核**：用户审看 5 段交付（焦点见五），seg-01 以 v2 为准。

### 八、验收状态汇总
| # | 验收项 | 状态 |
|---|---|---|
| ① | verify.py 全量 exit=0 全PASS | ✅ 120/120 |
| ② | 5段终版产物+sidecar+ffprobe汇总表 | ✅ 全齐（本节二/三） |
| ③ | 网盘归档完整+总目录分享链接 | ⚠️ seg-01原版+seg-05完整；4段mp4待回源（cron+直链即交付）；分享链接✅ |
| ④ | report终稿（5段表+审核结论+遗留） | ✅ 本节 |
| ⑤ | git commit+push（无二进制） | ✅ 见 git log |
| ⑥ | MemPalace留档+search回验 | ✅ 43de6235 update+top1 |
| ⑦ | 微信总结推送+message_id | ❌ 外部阻断（iLink session not ready，待用户重新配对） |
| ⑧ | manju v2.2.1 sync publish pushed | ✅ 2c66d2c |

> 结论：生产+归档交付+报告+git+MemPalace+技能同步 7 项完成；唯一未完成=⑦微信推送（iLink 会话外部阻断，需用户重新配对）。按协议「不完成未竟任务」kanban_block(needs_input)，总结已备好待配对后重发。

---

## 一、完成清单（T1–T4 产物路径）

### T1 — wuhoo-video-generation v2.1.0（SKILL.md 收尾）
- /home/admin/wuhoo-workspace/skills/shared/wuhoo-video-generation/SKILL.md
  （计价参考新增 HappyWan 百炼公示价小节、Pipeline 补 HappyWan 分支、Pitfalls 新增 8 条
  happywan 坑 + 旧 happyhorse 条目 12-24 补记、Changelog v2.1.0、References 列两份契约）
- 上游存量改动一并归档：gen_video.py（按模型分参数契约/预检/回退链/尾帧下载）、
  tests/test_gen_video.py（33 测试）、references/happywan-api-contract.md（新增）

### T2 — wuhoo-manju-storyboard v2.2.0（照片参考锁人物分支）
- /home/admin/wuhoo-workspace/skills/default/wuhoo-manju-storyboard/SKILL.md
  （新增「照片参考锁人物分支（happywan reference 模式，非 guimei 项目）」节；
  guimei 主路线与 i2v 关闭段逐字未动）
- /home/admin/wuhoo-workspace/skills/default/wuhoo-manju-storyboard/templates/multishot-r2v-photo.md
  （参数单 + 五段占位骨架 + 古诗穿越 6 镜 45s 完整示例 + 提交命令 + 自查清单）

### T3 — 古诗穿越 5 段分镜脚本
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/README.md（参数单/生产命令/预算/易错字注音）
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/storyboard.md（分镜总表）
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/segments/seg-01-shan-xing.txt（山行）
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/segments/seg-02-wang-tianmen-shan.txt（望天门山）
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/segments/seg-03-yin-hu-shang-chu-qing-hou-yu.txt（饮湖上初晴后雨）
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/segments/seg-04-wang-dongting.txt（望洞庭）
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/segments/seg-05-ye-shu-suo-jian.txt（夜书所见）
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/assets/README.md（照片要求，无占位图）
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/verify.py（83 项断言验收脚本）

### T4 — 本报告
- /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/report.md

## 二、验证证据（2026-12-24 实测）

1. `python3.11 -m pytest skills/shared/wuhoo-video-generation/tests/ -v`
   → **33 passed in 3.07s**（Python 3.11.13 / pytest 9.0.3；含 TestHappywanParameters 8 项、
   TestHappywanCombo 4 项、TestHappywanCli 2 项等 happywan 新增测试，全绿）。
2. `python3.11 docs/gushi-chuanyue-video/verify.py`
   → **总计 83 项检查：PASS 83，FAIL 0；结论：全 PASS；exit=0**。
   覆盖：5 段 prompt 非空、诗文全文逐字 substring、图1/图2 绑定与「不能共用同一张脸」
   一致性声明、服装锁定关键词、6 镜时间戳首尾相接覆盖 0–45s
   （[(0,7),(7,11),(11,18),(18,34),(34,39),(39,45)]）、诗人见面台词逐字、通用台词三句。

两项验证均一次通过，无需修复，无父卡交付缺陷。

## 三、归档与留档结果（2026-12-24 实测，全部完成）

- **git commit**：`9dae995`「视频技能支持 HappyWan + 分镜技能照片参考分支 + 古诗穿越5段分镜脚本」
  （16 files changed, 1533 insertions(+), 93 deletions(-)；严格限定三路径
  skills/shared/wuhoo-video-generation、skills/default/wuhoo-manju-storyboard、
  docs/gushi-chuanyue-video；无关改动 games/guimei 子模块、wuhoo-news-intel、
  wuhoo-rss-briefing、wuhoo-infra、wuhoo-netdisk 的 SKILL.md、trader tmp* 全部未触碰）。
- **git push origin hermes-agent**：成功，`f276ce2..9dae995 hermes-agent -> hermes-agent`
  （git@github.com:wuhoo-ai/wuhoo-workspace.git，一次成功零重试）。
- **技能同步**：
  - `bash scripts/sync_skills_to_publish.sh wuhoo-video-generation` → `sync wuhoo-video-generation (shared/)`
    + `publish repo pushed`；wuhoo-skills 仓库 commit `7f19cf5`「sync: 2026-12-24 skills export
    from workspace」，HEAD 与远端一致（7f19cf58386f9c576ca7535edf75f602996d67b6），工作区干净。
    wuhoo-manju-storyboard 不在发布白名单（内部技能，guimei 相关不发布），未导出，符合脚本约定。
  - `python3.11 scripts/sync_skills.py` → exit=0，输出「Tap add not available, using manual sync...
    Sync complete」但 fallback 未复制任何目录（脚本假设旧结构 skills/<dir>/SKILL.md，
    现为 skills/<profile>/<name>/）。**无实际影响**：~/.hermes/config.yaml 的
    skills.external_dirs 直接加载 /home/admin/wuhoo-workspace/skills/shared 与 default，
    本地运行时读的就是 workspace 本体，v2.1.0/v2.2.0 已即时生效（本会话预载技能即 v2.1.0）。
- **MemPalace 留档**（单 hub MCP，check_duplicate threshold=0.9 先行，返回 is_duplicate=false）：
  - drawer_id：`drawer_project-wuhoo-workspace_decision_c0a768c402f0880842ff0a73`
  - wing=project-wuhoo-workspace，room=decision，added_by=hermes，
    source_file=docs/gushi-chuanyue-video/README.md，filed_at=2026-12-24T12:12:11。
  - search 回验：query「古诗穿越 5段分镜 happywan」（wing 过滤）→ 新 drawer 排 **top 1**
    （similarity 0.719 / distance 0.281 / bm25 1.96），命中确认。
- **报告归档**：产物 commit 为 9dae995；本报告（含上述归档结果）另以 docs commit 归档，
  hash 见 git log（两段式避免「报告记录自身 hash」的循环依赖）。

## 四、下一步（待用户事项）

1. **待用户提供照片**：语文老师 teacher.jpg + 小学生 student.jpg
   （要求见 assets/README.md：正面清晰、现代服装、单人无遮挡；放入
   docs/gushi-chuanyue-video/assets/）。照片未到，本阶段零视频生成、零 Token Plan API 调用。
2. **试产 seg-01《山行》（720P）**，命令（长任务纪律：先 submit-only 拿 task_id）：
   ```bash
   cd ~/wuhoo-workspace/docs/gushi-chuanyue-video
   python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-video-generation/gen_video.py \
     --model happywan --prompt "$(cat segments/seg-01-shan-xing.txt)" \
     --ref-image assets/teacher.jpg --ref-image assets/student.jpg \
     --reference-task-type reference --resolution 720P --duration 45 --ratio 16:9 \
     --return-last-frame --submit-only --output out/seg-01.mp4
   # 拿 task_id 后有界续查下载（task_id 与 video_url 均 24h 有效，当天下载归档）
   python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-video-generation/gen_video.py \
     --task-id <task_id> --output out/seg-01.mp4
   ```
3. **人工审核 = 唯一终闸**（用户）：焦点见 README「审核焦点」节——人物长相与照片一致、
   师生不共脸、现代服装全程不变、诗文逐字无漏读、穿越场景古风写实、6 镜节奏。
4. **审核通过后批量** seg-02…seg-05（替换 prompt 文件名与输出名）；
   预算：720P ¥27/条 × 5 ≈ ¥135（Token Plan Credits 计，首发低至 5 折）；1080P ¥54/条 × 5 ≈ ¥270。
5. **网盘配对归档**（wuhoo-netdisk 技能）：`/wuhoo-assets/视频/gushi-chuanyue-<日期>/`，
   prompt.md + 成片配对；git 只留文本。跨境直传 ≥4MB 阻断时走百度离线下载回源（--offline）。

## 五、设计默认与可调项

| 项 | 默认（已定） | 可调 |
|---|---|---|
| 选诗 | 三年级上册 5 首课文古诗：山行/望天门山/饮湖上初晴后雨/望洞庭/夜书所见 | 换诗需重写对应段 prompt 并过 verify.py |
| 画幅 | 16:9 横屏 | 可改 9:16 竖屏（--ratio） |
| 服装 | 师生现代服装全程不变（穿越的是场景不是人） | 用户拍板后可改 |
| 老师角色 | 老师不穿越，留在现代课堂串场；学生穿越会诗人 | 用户拍板后可改 |
| 模型 | happywan 标准版（12-24 探针实证可调；happywan-prime 当前 404） | prime 上架后可切换 |
| 分辨率 | 试产 720P → 成片 1080P | 480P 降本 / 4K 仅 prime |
| 时长 | 45s × 6 镜（happywan 上限） | [2,45] 整数 |

## 六、单照片适配记录（T5a，2026-12-24，任务卡 t_f588369e）

### 起点与变更
- T3 原稿为双照片方案（图1=语文老师 teacher.jpg、图2=学生 student.jpg）。用户只提供了
  学生照片（微信），老师照片找不到，用户授权「你发挥吧」→ 老师改为文本锁定（与诗人同法）。
- 本卡把 5 段 prompt、verify.py、README、assets/README、storyboard 全部适配为
  **单照片（仅学生，@图1）+ 老师文本锁定**；诗文全文、6 镜时间戳、全部「」台词、
  诗人锁定段、BGM、负向清单一字未动（verify.py 既有断言全数保留）。

### 照片来源与裁切参数（实测，PIL 读取）
- 来源：用户微信提供的学生照片（餐厅环境照，全身入镜、人脸占比偏小）。
- 原图备份 `assets/student-original.jpg`：1280×2274、RGB。
- 参考图 `assets/student.jpg`：1080×1320、RGB，半身裁切——人脸与上装成为画面主体，
  人脸占比约 1/4，裁掉餐厅背景与下半身（下装改由 prompt 文本锁定）。
- 照片不进 git：`docs/gushi-chuanyue-video/.gitignore` 已排除 `assets/*.jpg`、
  `assets/*.jpeg`、`assets/*.png`、`out/`、`*.mp4`。

### 老师文本锁定设定（已定案，12-24 用户授权，5 段逐字一致）
语文老师（无参考图，按以下文本锁定，全片稳定）：约30岁女性，黑色齐肩直发，面容温和亲切，
淡妆；身穿米白色针织开衫，内搭浅蓝色翻领衬衫，深灰色长裙；只出现在镜头1与镜头6的现代课堂，
不穿越。音色：温和自然的成年女声，语速平缓。

### 学生绑定与下装锁定（已定案，5 段逐字一致）
@图1=小学生主角（唯一参考照片）：完全沿用图1孩子的外貌、发型与上装，排除原图背景；
出现在全部六个镜头；现代服装全程不变（包括古代梦境段落），这是穿越标记，绝不换古装。
上装=白色圆领短袖T恤，胸前横向4个浅棕色小动物立体贴布图案（以照片为准）；
下装照片未完整显示，锁定为浅色休闲长裤+白色运动鞋，全片不变。
音色为与图1孩子性别一致的童声（女童声），清亮。

一致性声明（新版）：老师与学生是两个不同的人，不能共用同一张脸；学生外貌发型服装以图1照片
为准全片稳定统一，不要换脸，不要服装漂移；老师外貌服装按文本锁定全片稳定；诗人外貌服装全片稳定。

### verify 项数与结果（2026-12-24 实测）
- `python3.11 docs/gushi-chuanyue-video/verify.py` → **总计 93 项检查：PASS 93，FAIL 0；
  结论：全 PASS；exit=0**（原 83 项 + 新增 10 项 = 每段新增负向断言「图2」不出现 1 项，
  加 CONSISTENCY_KEYWORDS 扩容「米白色针织开衫」「浅色休闲长裤」各 1 项 → 5×2=10）。
- CONSISTENCY_KEYWORDS 现为 `["图1", "不能共用同一张脸", "服装", "米白色针织开衫", "浅色休闲长裤"]`；
  新增负向断言「图2」不得出现在 prompt 中；POEMS / MEETING_LINES / COMMON_LINES /
  EXPECTED_SPANS / 时间戳与台词断言全部未动；pytest 入口 `total >= 83` 保留（现实际 93）。
- grep 验收：segments/*.txt 与 storyboard.md 无「图2」；segments/*.txt 无「teacher.jpg」；
  README 生产命令恰 1 个 `--ref-image assets/student.jpg`；5 段均含「米白色针织开衫」
  「深灰色长裙」「约30岁女性」「浅色休闲长裤」。

### 适配改动文件与 commit
- 5 段 prompt（segments/seg-01..05）：「二、参考素材绑定」改学生绑定段（@图1）+ 老师文本锁定段；
  「三、整体设定/主体」老师/学生行改写；全文 @图2→@图1、「老师（@图1）」→「老师（文本锁定）」、
  「学生（@图2）」→「学生（@图1）」；一致性声明换新版。
- verify.py：关键词与负向断言更新、docstring 同步。
- README.md：人物锁定规则、media 行（仅 student.jpg）、生产命令（单个 `--ref-image assets/student.jpg`）、
  设计默认节（老师设定/下装锁定/裁切说明已定案）、下一步（照片已到位）。
- assets/README.md：重写为单照片方案（student.jpg=@图1 唯一参考；teacher.jpg 不再需要；
  student-original.jpg 原图备份；裁切说明）。
- storyboard.md：人物锁定行、media 顺序行、全部「老师（@图1）」→「老师（文本锁定）」、
  「学生（@图2）」→「学生（@图1）」。
- commit：`bdac7cc`（prompt 5 段 + verify.py + .gitignore 排除照片与成片）；本报告与文档
  （README / assets/README / storyboard / report）随后续 commit 入库（仅文本，无 jpg 误入）。
- 补充 commit：`2ae4aea`（README/assets README/storyboard/report 同步），已 push origin/hermes-agent。

## 七、seg-01《山行》试产（T5，2026-12-24，任务卡 t_911a2703）

### 预检（全 PASS，2026-12-24 实测）
- 照片预检：`assets/student.jpg` 1080×1320、RGB、JPEG、196210B
  （短边 1080≥720 ✓、≤30MB ✓、无透明通道 ✓）；单照片方案，不需要 teacher.jpg。
- `python3.11 verify.py --seg 1` → 17/17 PASS，exit=0
  （时间戳 [(0,7),(7,11),(11,18),(18,34),(34,39),(39,45)]，后两句「」出现 3 次，负向「图2」不出现）。
- `.gitignore` 核验：`out/`、`assets/*.jpg`、`assets/*.jpeg`、`assets/*.png`、`*.mp4` 均已排除。

### 提交与生成记录
- **task_id：`194bb551-fcd5-4858-8665-e9bd8b9cc368`**；model_used=happywan（标准版，无回退；
  未尝试 happywan-prime，12-24 探针已证 404）
- 参数：reference_task_type=reference｜720P｜16:9｜duration=45｜audio=true｜watermark=false｜
  return_last_frame=true｜media=assets/student.jpg（唯一一张，@图1；老师文本锁定无参考图）
- prompt：segments/seg-01-shan-xing.txt 全文（6464B，逐字提交，happywan 无 prompt_extend）
- 时间线（API 时间为准）：提交 2026-12-24 **14:56:07.736** → 完成 **15:07:32.984**（约 11 分 25 秒）
  → 本地保存 15:09:06 | usage: duration=45.0s fps=24 SR=720 ratio=16:9 video_count=1
  input_video=0.0s output_video=45.0s dynamic_range=sdr；video_url/last_frame_url 见 out/seg-01.json

### 成片验证（验收标准⑤，全 PASS）
- `out/seg-01.mp4` 43872808B（41.8MB）+ `out/seg-01_lastframe.jpg`（46064B 尾帧）+
  `out/seg-01.json`（sidecar）+ `out/seg-01-prompt.md`（网盘配对用，自包含逐字 prompt+参数单+元数据）
- ffprobe 断言：**duration=45.042s ∈ [43,47] PASS｜1280×720 短边 720 PASS｜h264 视频 + aac 音频流 PASS**
- sidecar 断言：task_id=194bb551… / usage / video_url 三字段齐全 PASS
- **坑+修复（已修技能 v2.1.1，commit f2f24b7）**：`--task-id` 续查路径的 sidecar 用续查 CLI
  默认值写 model（原值 wan3.0-video-prime / parameters={}）；据提交 stdout（model_used=happywan）+
  usage（fps=24、45s 超 wan3.0 上限 30s）修正为 happywan 及提交时实际参数，加 `sidecar_correction`
  留痕；原始件本地留档 `out/seg-01.resume-raw.json`。gen_video.py 修复：`--submit-only` 写提交
  sidecar（write_submit_sidecar），`--task-id` 续查同 task_id 合并（load_prev_sidecar）；
  新增 TestResumeSidecarMerge 3 测试，pytest **36 passed**；SKILL.md Pitfalls 补录、版本 2.1.1。

### 网盘配对归档（验收标准⑥，PASS）
- 路径：**`/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01/`**（后续卡复用目录名
  `gushi-chuanyue-20261224`；`upload_deliverable.py` 用 `--name gushi-chuanyue --date "20261224/seg-0N"`
  组合出该结构，T6 照抄）
- 内容（`pcs.sh ls` 实测）：prompt.md 8.72KB｜seg-01.mp4 41.84MB｜seg-01.json 7.93KB｜
  seg-01_lastframe.jpg 44.98KB；`pcs.sh meta` size=43872808 精确匹配
- **回源重试记录**：首个 cloud_dl 任务 `6844155058` status=5 失败（file_size=1 假完成；nginx
  日志只有 15:32:11 一个 HEAD→200、无任何 GET/Range = 坏节点卡死）→ `list_task` 查重无重复 →
  重试任务 `6844158817` status=0、43872808/43872808 达标（约 2.5 分钟）→ 落盘完成。
  布点文件已删，直链已 404。
- **sha256 金标准**：本地 vs 网盘回传下载（out/verify/）逐字节一致：
  `0a7d0aaa590ce8db44d95e2f10c3bdccd6453619bb88549a245f56e8ed9a514c`
- 分享链接（7 天有效，shareID 60943937442）：
  `https://pan.baidu.com/s/1fIBabKDI94xprpG4phg4HA?pwd=7ba3`

### 微信审核包（验收标准⑦，已发送）
- message_id：**`hermes-weixin-c5453e3bb25e4810907aa39adde8ad93`**，目标 weixin DM，
  2026-12-24 15:45 CST。内容：分享链接 + 审核焦点 5 条（人物一致/朗诵完整/时间戳执行/台词音色/
  穿越转场）+ 设定说明（老师文本锁定、学生下装锁定浅色长裤、照片半身裁切风险）+ 请拍板 2 项
  （①批量 720P≈¥27/条 还是 1080P≈¥54/条；②若 1080P，seg-01 是否重产）。

### 状态与下一步
- 已按崩溃续点纪律逐步 commit：`1cd6d7c`（预检+提交续点）、`f2f24b7`（技能 v2.1.1）、本节 commit。
- **待用户人工审核（唯一终闸）+ 拍板 2 项**；T6（t_6affb639，seg-02 批量）须用户审核通过后由
  编排者 unblock（`hermes kanban unblock t_6affb639`；批量分辨率按拍板结果，卡面未更新即 720P）。
- 照片与成片未进 git（.gitignore 排除；out/ 全部本地）。

---

## seg-01 用户审核结论与精修记录（T5b，2026-12-24）

### 用户反馈原话（唯一终闸）
用户审看 seg-01《山行》试成片（task 194bb551，720P/45s）后指出两处客观逻辑错误：
1. 「主角课堂坐姿方向和其他同学不一样」
2. 「视频末尾出现了两位古代诗人」

用户指示：精修分镜提示词、做客观元素限制、确保逻辑合理，自查通过后批量生产其余段。

### 精修内容摘要（只加约束，不改既有内容）
- **A 客观逻辑公理块**（5 段一致，放在一致性声明之后）：课堂空间公理（课桌成排全部朝向讲台，
  主角与同学同向面朝讲台，主角课桌朝向绝不与同学不同）/机位连续公理（镜头1与镜头6同一机位
  同一轴线，主角同一课桌同一座位惊醒坐直）/诗人唯一性公理（全片唯一单人实例，任何镜头最多
  一个诗人，禁止复制/分身/两个诗人）/时空闭环公理（1-2现代→3-5古代→6现代，诗人与古代人物/
  道具绝不进入镜头6，现代元素绝不进入镜头3-5，学生现代服装唯一例外）/人物数量公理（课堂=
  老师1+主角1+若干同向坐姿同学，古代=诗人1+主角1无路人）。
- **B seg-05《夜书所见》村童特例**：人物数量公理追加+两个村童（总角发髻粗布短衣，不是诗人，
  「知有儿童挑促织」合法场景元素勿删），只在镜头3-5绝不进入镜头6；叶绍翁唯一单人实例，
  村童与诗人不同角色禁止混淆/复制。
- **C 镜头1/6 描述增补**：镜头1 注明教室后侧方偏正视角中景（与镜头6同一机位）+背景同学同向
  面朝讲台而坐、主角课桌朝向与同学一致；镜头6 开头加课堂只有老师/主角/同向而坐同学无古代
  人物+学生在镜头1同一课桌同一座位惊醒坐直+与镜头1同一机位同一轴线。
- **D 负向清单追加**（每段末尾）：不要两个诗人/诗人分身；课堂镜头不要古代人物/古装人物；
  不要主角课桌朝向与同学不同；不要镜头6出现诗人或古代道具。
- **E 一字未动**：诗文全文/6 镜时间戳骨架/全部「」台词/学生@图1绑定段/老师文本锁定段/
  诗人外貌锁定段/BGM 条款全部保持原样（verify.py 既有 93 项断言保证）。
- 补充：课堂空间公理增写「所有课桌与学生一律朝向讲台，主角朝向讲台绝不偏移」以满足
  「朝向讲台」逐字关键词断言（A 块原文用「面向讲台/面朝讲台」，不含「朝向讲台」连续子串）。

### 批量批准与分辨率
用户已批准自查通过后批量生产其余段；分辨率未另行拍板 → 按默认 **720P**（≈¥27/条）。
本卡（T5b）只精修 prompt + 更新验收脚本，**不生产视频**；批量由后续卡执行。

### verify 新项数与结果
- verify.py 断言⑥新增：每段 5 个客观逻辑公理关键词（朝向讲台/同一机位/唯一单人实例/
  绝不进入镜头6/两个诗人）×5 段=25 项，seg-05 村童特例 2 项（两个村童/不是诗人），共 **+27 项**。
- 93 → **120 项全 PASS，exit=0**；pytest test_full_acceptance **1 passed**。
- 既有 93 项断言全部保留（诗文/时间戳/台词/人物锁定逐字未动）。

### 同步更新与归档
- storyboard.md：全局约束区加客观逻辑公理摘要；镜头1/6 行补同向坐姿与同一机位描述。
- README.md：新增「客观逻辑公理」节（5 公理全文+seg-05 村童特例）；审核焦点加课堂朝向一致/
  诗人唯一/片尾无古代人物；自检节 93→120 项+断言⑥。
- 仅文本入 git；照片/成片不进 git，out/ seg-01 产物未动。

---

## seg-01-v2 重产记录（T5c，2026-12-24，精修版提示词，用户已拍板）

### 前置验证（验收①②，PASS）
- `verify.py --seg 1`：**22/22 全 PASS，exit=0**（含 T5b 新公理断言：朝向讲台/同一机位/唯一单人实例/绝不进入镜头6/两个诗人）。
- 照片预检：assets/student.jpg 1080×1320 RGB（短边 1080≥720）；老师无照片（文本锁定），media 仅 1 张 @图1。
- 原版 out/seg-01.mp4（43872808B，task 194bb551）保留未动，供对比。

### 提交（验收③，PASS）
- **task_id：`b7f684da-2260-4c04-baee-a1b10571f975`**，提交时间 2026-12-24 17:44:57 CST。
- 命令：`gen_video.py --model happywan --prompt "$(cat segments/seg-01-shan-xing.txt)" --ref-image assets/student.jpg --reference-task-type reference --resolution 720P --duration 45 --ratio 16:9 --return-last-frame --submit-only --output out/seg-01-v2.mp4`
- model_used=happywan（无回退）；提交 sidecar `out/seg-01-v2.json` 已落盘（v2.1.1 提交事实完整：prompt 全文+parameters+submit_time）。
- 提示词=精修版 segments/seg-01-shan-xing.txt（T5b commit ee07d75）：五公理注入+负向追加，诗文/时间戳/台词逐字未动。

### RESUME 续点（崩溃恢复用）
- 已完成：verify①、照片预检②、提交③（本节+kanban comment+commit）。
- 下一步：续查下载 → ffprobe/sidecar 断言④ → 网盘配对归档⑤（/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2/，--offline）→ 微信短消息⑥ → 本节补全+commit⑦。
- 续查命令：`python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-video-generation/gen_video.py --task-id b7f684da-2260-4c04-baee-a1b10571f975 --max-wait 540 --output out/seg-01-v2.mp4`（--output 必须与提交一致以合并 sidecar；有界续查≤3次，未完成写 RESUME block，不重新提交）。
- task_id/video_url 24h 有效（至 12-25 17:44 前必须下载归档）。
- 续查日志：续查#1 17:47→18:01 有界等待 540s 超时（任务仍 RUNNING）→ 续查#2 18:02→18:09 崩溃
  （httpx.RemoteProtocolError: Server disconnected，轮询连接瞬断，poll_task 无重试）→ 续查#3 18:12→18:17
  同因崩溃 → 修 gen_video.py poll_task 容错（httpx.HTTPError 重试 15s、连续 10 次才放弃，commit 8f31fbc）
  → 续查#4 18:19→18:25 **SUCCEEDED 并下载成功**（轮询中途 net error 1 次自动恢复，证明修复生效）。

### 出片与断言（验收④，PASS）
- **out/seg-01-v2.mp4**：39,375,666 B（37.6MB），ffprobe **duration=45.042s** ∈[43,47] PASS；
  **1280×720** 短边 720 PASS；**h264 + aac**（含音频流）PASS；fps=24。
- 尾帧 out/seg-01-v2_lastframe.jpg 46624B（return_last_frame）。
- sidecar out/seg-01-v2.json：v2.1.1 合并正确（model_used=happywan、prompt 全长 2902 字、
  parameters 全、usage={duration:45.0,SR:720,fps:24,ratio:16:9,video_count:1,
  output_video_duration:45.0,input_video_duration:0.0,dynamic_range:sdr}）。
- 原版 out/seg-01.mp4（43872808B，15:09）保留未动。
- 网盘配对 prompt.md 已生成 out/seg-01-v2-prompt.md（10874B，精修版 prompt 逐字 2902 字内嵌）。

### RESUME 续点 v2（崩溃/超时恢复用，18:27 更新）
- 已完成：①verify ②照片预检 ③提交 ④出片+ffprobe/sidecar断言 → 均 PASS。
- 进行中：⑤网盘 --offline 归档（后台运行，日志 out/v2-offline.log，目标
  /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2/，含 prompt.md+seg-01-v2.mp4
  +seg-01-v2.json+seg-01-v2_lastframe.jpg）。
- 未做：⑥微信短消息（分享链接+两处修复说明+请用户确认修复效果，记 message_id）；
  ⑦本节补全+commit。
- 恢复动作：先 `tail out/v2-offline.log` + `pcs.sh ls /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2/`
  确认归档是否完成（若 vcode 风控 → 降级发 HTTPS 直链，不 OCR）；再建分享链接发微信；最后补全本节并 commit。
- **网盘更新（18:32）**：小文件（prompt.md 10.62KB / seg-01-v2.json 9.24KB / seg-01-v2_lastframe.jpg 45.53KB）
  已直传落盘（ls 实证）；mp4 离线回源首任务失败（回源取到 976380B 错误页「回源尺寸不符」）→
  布点保留 `/var/www/media-temp/5188b8ec0bbd2550d2eac4b2905daa33/`（文件 39375666B，HEAD 200）→
  重试 cloud_dl **task_id 6844248108**（18:32:10，offline_deliver.py 后台，日志 out/v2-offline-retry.log）。
  下一步：等落盘→`pcs.sh ls` 验证→`pcs.sh share set /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2 --period 7 -f`
  →微信短消息（weixin:o9cq804F5CLA_CCnVkVftOlzExYg@im.wechat）→ 清布点 sudo rm。
- **网盘更新（18:36）**：重试 cloud_dl 6844248108 也失败（`file_size=1 期望=39375666` 假完成，
  同 T5 首任务模式）→ 两次回源均未落盘。布点仍在 `/var/www/media-temp/5188b8ec0bbd2550d2eac4b2905daa33/`
  （seg-01-v2.mp4 39375666B，curl HEAD 200，18:36 复核）。**worker 3600s 上限将至，主动 block**。

### RESUME v4（下一步 run 照此执行，禁止重新提交视频）
1. `pcs.sh ls /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2/` 确认现状（应有 3 文件：prompt.md
   10.62KB / seg-01-v2.json 9.24KB / seg-01-v2_lastframe.jpg 45.53KB；缺 seg-01-v2.mp4）。
2. 续跑第三次 cloud_dl（布点先复核 HEAD 200，若文件没了先按 T5 法重新布点）：
   `python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-netdisk/scripts/offline_deliver.py --url https://wuhoo.shanavasa.click/media-temp/5188b8ec0bbd2550d2eac4b2905daa33/seg-01-v2.mp4 --save-path "/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2" --name seg-01-v2.mp4 --size 39375666 --timeout 420 --interval 10`
   （重添加前先 list_task 按 source_url token 查重，防重复文件；两次失败任务 6844245431（首，v2-offline.log）/ 6844248108（重试，v2-offline-retry.log））
   仍失败（第 3 次）→ 按技能降级：把布点 HTTPS 直链发用户（terminal+微信 hermes send）请其自行下载放入网盘目录，
   不 OCR 验证码；布点保留到用户确认。
3. 落盘后：`pcs.sh ls` 验证 4 文件齐 + `pcs.sh meta` size=39375666。
4. 建分享：`bash ~/wuhoo-workspace/skills/shared/wuhoo-netdisk/scripts/pcs.sh share set /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2 --period 7 -f`
   （记 shareID；T5 同为 7 天）。
5. 微信短消息（短=不触限流）：目标 weixin:o9cq804F5CLA_CCnVkVftOlzExYg@im.wechat，
   `hermes send --to weixin:o9cq804F5CLA_CCnVkVftOlzExYg@im.wechat --file out/v2-review-msg.txt`
   内容=分享链接+两处修复说明（课堂朝向统一/诗人唯一+片尾无古代人物）+请用户确认逻辑修复效果；
   记 message_id 到本节。
6. 清布点：`sudo rm -rf /var/www/media-temp/5188b8ec0bbd2550d2eac4b2905daa33/`（确认分享链接可用后）。
7. 补全本节（验收⑤⑥⑦ PASS 记录）+ git commit 仅文本（report.md，可含 out/build_prompt_md_v2.py）。
8. 最后 kanban_complete（子卡 t_6affb639 已由编排者 unlink 并 ready，无门控冲突）。

### 收尾记录（Run 40，18:40–19:35 CST，RESUME v4 执行结果：⑤ 降级 / ⑥ 已发 / ⑦ 已提交，等用户）

**① - ④ 回顾**：verify 22/22 PASS、照片预检 PASS、提交 task `b7f684da-2260-4c04-baee-a1b10571f975`、出片
out/seg-01-v2.mp4（45.042s/1280×720/h264+aac/37.6MB）均 PASS（原版 out/seg-01.mp4 保留未动）。

**⑤ 网盘归档 —— 自动回源未走通，按批准路径降级**
- 现状：`/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2/` 已有 3 小文件（prompt.md 10.62KB /
  seg-01-v2.json 9.24KB / seg-01-v2_lastframe.jpg 45.53KB），**缺 seg-01-v2.mp4**（39,375,666B）。
- cloud_dl 共 4 次尝试全部失败（status=5、file_size=1 假完成）：
  1. `6844245431`（18:26，旧 URL token 5188b8ec）— 失败；
  2. `6844248108`（18:32，旧 URL 重试）— 失败（nginx 日志仅 1 次单连接 200 GET 704179B
     即断，非 Range）；
  3. `6844261447`（18:44，旧 URL 第 3 次，日志 out/v2-offline-retry3.log）— 失败
     （**百度完全未回源**：nginx 无新 HEAD/GET）；
  4. `6844264938`（19:03，**新 token 1698b95a 新 URL**，验证「URL 级失败缓存」假设，日志
     out/v2-offline-retry4.log）— 仍失败（仅百度探针 HEAD 200，无 GET；新 source_url_id
     3951463053145749731 说明非 URL 缓存）。
- 根因排查（对照 15:40 成功的 T5 task 6844158817）：
  - 成功模式 = 百度 113.200.3.x 节点群 **Range GET 206 分片 4MB** 多节点并行，约 2.5 分钟拉完；
  - 失败模式 = 探针 HEAD 200 后无 GET（或单连接 200 被截断）；
  - 服务端自检全正常：`accept-ranges: bytes`、手工 Range 请求实测 206 恰 4,194,304B、
    HEAD content-length=39375666 与本地一致、nginx location 无 rate limit、error.log 无异常；
  - 判定：**百度侧风控/服务异常**（连续失败后 add_task 仍返回 task_id 但任务静默失败）。
    按技能「连续失败会升级风控」告诫，4 次后停止自动重试，不再 add_task。
- **降级动作（技能 v4 步骤 2 批准路径）**：布点 HTTPS 直链发用户（terminal + 微信双通道），
  请用户自行下载后放入网盘目录完成配对；不 OCR 验证码。
  - 新布点（保留）：token `1698b95a8a5843dcb97f0871ad28e03d`，
    `https://wuhoo.shanavasa.click/media-temp/1698b95a8a5843dcb97f0871ad28e03d/seg-01-v2.mp4`
    （19:02 建，HEAD 200，39,375,666B）
  - 旧布点 `5188b8ec0bbd2550d2eac4b2905daa33` 亦保留至用户确认后一并清理。
- 分享链接：未建（网盘目录缺 mp4，待用户补件后再 `share set`）。

**⑥ 微信推送（已发，19:22 CST）**
- 命令：`hermes send --to weixin:o9cq804F5CLA_CCnVkVftOlzExYg@im.wechat --file out/v2-review-msg.txt`
  → exit=0，stdout `sent`。
- message_id：**未捕获**——hermes send 未带 `--json`，adapter 客户端随机生成的
  `hermes-weixin-<uuid>` 不落盘（T5 的 c5453e3b… 是带 --json 才拿到的）；发送事实以 exit=0
  `sent` 为准，不编造 ID。
- 内容：新版说明（task b7f684da，45s/720P/含音频）+ 两处修复（① 课堂坐姿朝向统一、全体面向讲台
  同一机位；② 诗人唯一仅杜牧、片尾无古代人物、时空闭环）+ 视频直链 + 网盘缺 mp4 请用户协助放入
  `/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2/`（或回复另想办法）+ 请用户确认逻辑修复效果。

**⑦ 报告与提交**：本节更新 + commit（仅文本）。

### RESUME v5（等用户，blocked-needs_input）
- 已全做完能做的：①-④ PASS；⑤ 降级直链已双通道发出（布点 1698b95a + 5188b8ec 保留）；
  ⑥ 微信已发（message_id 未捕获）；⑦ 提交。
- 待用户：① 确认两处逻辑修复效果；② 从直链下载 seg-01-v2.mp4 放入网盘目录（或指示其他归档办法）。
- 用户放入后收尾步骤：`pcs.sh ls`+`pcs.sh meta` 验证 size=39375666 → `pcs.sh share set
  /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01-v2 --period 7 -f` → 清两个布点
  `sudo rm -rf /var/www/media-temp/1698b95a8a5843dcb97f0871ad28e03d /var/www/media-temp/5188b8ec0bbd2550d2eac4b2905daa33`
  → 补记 + complete。
- 禁止重新提交视频（b7f684da 已出片）；若用户另选归档办法（NAS/国内出口等），照用户指示办。

## seg-02《望天门山》批量生产（T6，2026-12-24，任务卡 t_1db6a15c，720P）

### 前置确认（验收①②，PASS，18:41–18:45 实测）
- report.md 含 seg-01 试产节（第七节）+ seg-01-v2 精修重产节 ✓。
- assets/student.jpg：1080×1320 RGB，短边 1080≥720 ✓；老师无照片（文本锁定）✓。
- .gitignore 排除 out/、assets/*.jpg、*.mp4 ✓（照片/成片不进 git）。
- `python3.11 verify.py --seg 2`：**22/22 PASS，exit=0**（含客观逻辑公理 5 关键词断言、
  诗文逐字、6 镜时间戳 0–45s 首尾相接、「图2」负向断言）。

### 提交（验收③，PASS）
- **task_id = 5423cf92-d924-4362-9645-7b7e29d110e2**，提交时间 **2026-12-24 18:45:19**。
- model_requested=model_used=**happywan**（无回退；prime 404 禁用，未触碰）。
- 参数：reference（单照片 @图1=student.jpg）/ 720P / 16:9 / duration=45 / audio=true /
  watermark=false / return_last_frame=true。prompt=segments/seg-02-wang-tianmen-shan.txt
  逐字（8190B，精修版含客观逻辑公理）。
- 提交 sidecar：out/seg-02.json（v2.1.1+ 提交即落盘，续查同 --output 合并）。
- 输出目标：out/seg-02.mp4（+ out/seg-02_lastframe.jpg 尾帧）。

### RESUME 续点（崩溃/超时恢复用，禁止重新提交视频）
- 已完成：①前置确认 ②verify --seg 2 ③提交+落盘。
- 进行中：④续查下载（--task-id 5423cf92-d924-4362-9645-7b7e29d110e2 --max-wait 540
  --output out/seg-02.mp4，有界≤3次；task_id/video_url 24h 有效，即 12-25 18:45 前）。
- 未做：④ffprobe 断言（43–47s/短边720/含音频流）+ sidecar usage 核验 →
  ⑤网盘配对归档 /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-02/
  （prompt.md+成片，--offline；upload_deliverable.py --name gushi-chuanyue --date "20261224/seg-02"）→
  ⑥本节补全+git commit 仅文本。⑦本卡不发微信（批量静默，T10 统一推送）。
- 恢复动作：先 `ls out/seg-02*` 看是否已出片；未出片则续查（勿重新提交）；
  已出片则从 ffprobe 断言续。网盘坑参照 seg-01-v2 节（cloud_dl 假完成 file_size=1 →
  list_task 查重后重试；3 次失败 → 降级发 HTTPS 直链，不 OCR）。

### RESUME v2（3 次有界续查用尽，19:22 block；下一步 run 照此执行，禁止重新提交视频）
- **状态快照（19:22:11 API GET 实证）**：task **5423cf92-d924-4362-9645-7b7e29d110e2**
  仍 **RUNNING**；submit_time 2026-12-24 18:45:18.858，scheduled_time 18:45:18.987
  （无排队延迟）；usage=None、无 video_url；无 message/error。已跑 37 分钟（seg-01 约 11 分钟、
  seg-01-v2 约 13 分钟，本次明显偏慢但无失败信号）。
- **3 次有界续查**（均 --max-wait 540 前台/后台有界等待，各 540s 超时）：
  ① 18:50–18:59（out/seg-02.resume.log，途中有 1 次 `poll net error 1` ConnectError 自动恢复
  ——v2.1.2 容错生效）；② 19:03–19:12（out/seg-02.resume2.log）；③ 19:13–19:22
  （out/seg-02.resume3.log）。3 次全部 `Timed out after 540s`，exit=1（超时非失败）。
- **24h 有效期**：task_id/video_url 有效至 **2026-12-25 18:45:19**。
- **下一步 run 动作（按序）**：
  1. 续查下载（第 4 次，仍勿重新提交）：
     `cd ~/wuhoo-workspace/docs/gushi-chuanyue-video && python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-video-generation/gen_video.py --task-id 5423cf92-d924-4362-9645-7b7e29d110e2 --max-wait 540 --output out/seg-02.mp4`
     若轮询返回 FAILED：读 out/seg-02.json/日志的 output.message，按错误类型处理（内容审核→改
     prompt 需用户拍板，勿原样重试烧钱）写 RESUME block。
  2. 出片后断言④：ffprobe 43–47s / 短边 720 / 含音频流；sidecar usage 非空。
  3. 生成 prompt.md：`python3.11 out/build_prompt_md_seg02.py`（已写好，含断言；
     产出 out/seg-02-prompt.md，模板同 seg-01-v2）。
  4. 网盘配对归档⑤（`--name gushi-chuanyue --date "20261224/seg-02"` → 目标
     `/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-02/`，含 prompt.md+seg-02.mp4
     +seg-02.json+seg-02_lastframe.jpg）：因 mp4 ~40MB 必 `--offline`（cloud_dl 回源）；
     先看 `pcs.sh ls /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-02/` 防重复；
     cloud_dl 假完成（file_size=1）→ list_task 按 source_url 查重再重试；3 次失败→降级发
     HTTPS 直链，不 OCR。参考 T5 seg-01 成功记录（重试一次即落盘，2.5 分钟）。
  5. report.md 本节补全（④⑤ PASS 记录+sha256）→ git commit 仅文本 →
     **kanban_complete**（本卡不发微信，T10 汇总推送）。
- 注意：卡面 max-runtime 3600s；本 run 18:41 起、19:22 block，续查+归档请在下一 run 开头直接做。

### 出片与验收（验收④，PASS，19:28 实测）
- **第 4 次续查一次成功**：先 API GET 实证 `task_status=SUCCEEDED`（submit 18:45:18.858 →
  end 19:23:42.554，耗时 **37 分 24 秒**），再 `gen_video.py --task-id 5423cf92-d924-4362-9645-7b7e29d110e2
  --max-wait 540 --output out/seg-02.mp4` 下载成功（未重新提交）。
- **out/seg-02.mp4 = 44,625,743 B（42.6 MB）**；sha256
  `937c40be787757bfdea82619485afb6a047cbf5156d5a82747975daffa09e41c`。
- **ffprobe 断言全 PASS**：format duration 45.041667s ∈ [43,47]；1280×720（短边 720）；
  video h264 24/1 fps dur 45.041667 nb_frames 1081；audio aac dur 45.041 nb_frames 2113。
  （ffprobe 不在默认 PATH，用 `$HOME/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffprobe`。）
- **sidecar out/seg-02.json**：task_id / usage（duration=45.0, SR=720, fps=24, ratio=16:9,
  output_video_duration=45.0, dynamic_range=sdr）/ video_url / last_frame_url / end_time 齐；
  `status` 键缺失（脚本未回写终态）——**按 usage 非空 + end_time + ffprobe 三项判定 PASS，
  接受此条件**，已在 prompt.md 元数据区注明。
- 尾帧 out/seg-02_lastframe.jpg = 48,306 B；usage=45.0s 即 720P 计价 ¥0.6/s ≈ **¥27**。
- **prompt.md**：`python3.11 out/build_prompt_md_seg02.py` → out/seg-02-prompt.md 10,857 B，
  逐字 2,910 字符（与 sidecar prompt_len 一致）+ ffprobe/sidecar 断言全 `[OK]`。
- 旁证：同刻 seg-04 续查返回 `FAILED: token-plan 1-month quota has been exhausted`
  （reset 12-24 16:00 UTC = 12-25 00:00 CST）。本段 19:23:42 已出片，**未受配额耗尽影响**；
  配额耗尽的影响见 seg-04 节 RESUME v2。

### 网盘归档（验收⑤，**部分完成**：小文件 PASS，成片回源被百度风控拦截 → 降级直链）
- 19:30:20–19:30:24 `upload_deliverable.py --offline`：**小文件直传成功** →
  /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-02/ 现含
  prompt.md 10.60 KB / seg-02.json 9.25 KB / seg-02_lastframe.jpg 47.17 KB
  （19:31 `pcs.sh ls` 验证 3 文件）。
- 布点已建且存活：[布点] https://wuhoo.shanavasa.click/media-temp/473ca15968f005b8c53f062f92183c91/seg-02.mp4
  （HEAD 200，44,625,743 B，video/mp4）。
- **cloud_dl 回源失败（百度侧）**：offline_deliver 的 add_task 返回非 JSON（HTML 错误页，
  JSONDecodeError）；探针复测 add_task 直接 HTTP **404「页面不存在」**；
  `list_task` 只有 seg-03/05 旧任务，**本 token 无已建任务**（未产生重复文件，前缀同名风险已排除）。
  判定=**百度 cloud_dl 写接口风控**（同刻 T5c/T7/T9 完全同现象：seg-03 19:29 add_task 4 连 404、
  seg-05 假完成 file_size=1）。按技能「连续失败会升级风控」**停止重试**（本卡 add_task 共 2 次），不 OCR。
- **降级直链（布点保留）**：https://wuhoo.shanavasa.click/media-temp/473ca15968f005b8c53f062f92183c91/seg-02.mp4
  （44,625,743 B，HEAD 200；服务器目录 /var/www/media-temp/473ca15968f005b8c53f062f92183c91）。
- 本卡**不发微信**（⑦）；由编排者/T10 汇总推送：把 seg-02（及 seg-01-v2/03/05）直链一并给用户，
  用户下载后放入各自网盘目录，或待风控解除后重试 add_task 回源。
- 用户放入后收尾：`pcs.sh ls` + `pcs.sh meta` 验证 size=44625743 →
  清布点 `sudo rm -rf /var/www/media-temp/473ca15968f005b8c53f062f92183c91` → 补记。

### RESUME v3（等外因，blocked-needs_input；禁止重新提交视频）
- 已全做完能做的：①前置 PASS ②verify --seg 2 22/22 PASS ③提交 PASS ④出片+断言 PASS
  ⑥report 本节补全+commit。
- ⑤ 缺 seg-02.mp4 入网盘，阻塞在**百度 cloud_dl 写接口 404（风控）**，非本段问题。
- 重试动作（间隔 ≥30 分钟、勿连打）：先 `pcs.sh ls /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-02/`
  确认 mp4 未出现 → 探针 `list_task` 按 source_url token 473ca159 查重 → 无则
  `python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-netdisk/scripts/upload_deliverable.py --type 视频 --name gushi-chuanyue --date "20261224/seg-02" --prompt out/seg-02-prompt.md --asset out/seg-02.mp4 --extra out/seg-02.json --extra out/seg-02_lastframe.jpg --offline`
  （小文件同名跳过不覆盖；布点目录已在，会重建 token）。
- 24h 约束只剩 task_id/video_url（至 12-25 18:45）；本地 mp4 已在手，不受影响。

## seg-05《夜书所见》批量生产（T9，2026-12-24，任务卡 t_c98a6f52，720P）

### 前置确认（验收①②，18:47–18:51 实测）
- assets/student.jpg：1080×1320 RGB（196210B），短边 1080≥720 ✓；老师无照片（文本锁定）✓。
- .gitignore 排除 out/、assets/*.jpg、*.mp4 ✓（照片/成片不进 git）。
- `python3.11 verify.py --seg 5`：**24/24 PASS，exit=0**（含客观逻辑公理 5 关键词断言 +
  村童特例「两个村童」「不是诗人」、诗文逐字「知有儿童挑促织」挑=tiǎo 注音锁定、
  6 镜时间戳 [(0,7),(7,11),(11,18),(18,34),(34,39),(39,45)] 首尾相接、「图2」负向断言）。
- **批量并行说明（编排者 18:40 unlink 父链放行）**：本卡与 T6 新卡（t_1db6a15c，seg-02）/
  T7（t_73477064，seg-03）/T8（t_0837973c，seg-04）并行生产。卡面「report.md 含 seg-01–04
  完成节」为串行链旧表述：提交时 seg-01/seg-01-v2 完成节在档，seg-02 提交节在档（18:45），
  seg-03/04 由兄弟卡进行中，完成节将陆续落盘。批量分辨率按 T5b 记录默认 **720P**（用户未另行拍板）。

### 提交（验收③，PASS）
- **task_id = 16343297-f1f9-4ad2-85e5-2862b2bf6bbf**，提交时间 **2026-12-24 18:51:04**。
- model_requested=model_used=**happywan**（无回退；happywan-prime 404 禁用，未触碰）。
- 参数：reference（单照片 @图1=student.jpg，老师文本锁定无参考图）/ 720P / 16:9 /
  duration=45 / audio=true / watermark=false / return_last_frame=true。
  prompt=segments/seg-05-ye-shu-suo-jian.txt 逐字（精修版含客观逻辑公理+村童特例，
  happywan 无 prompt_extend，原样提交）。
- 提交 sidecar：out/seg-05.json（v2.1.1+ 提交即落盘，续查同 --output 合并）；
  提交日志 out/seg-05-submit.log。
- 输出目标：out/seg-05.mp4（+ out/seg-05_lastframe.jpg 尾帧）。

### 出片与验收（验收④，PASS，19:01）
- 续查#1 一次成功：`--task-id 16343297… --max-wait 540`，19:00:18 SUCCEEDED，19:01 下载完成
  （out/seg-05-resume1.log，resume1_exit=0；提交 18:51:03.862 → 完成 19:00:18.408 ≈9分15秒）。
- 产物：**out/seg-05.mp4 43,445,617B（41.4MB）** + out/seg-05_lastframe.jpg 40,896B；
  out/seg-05.json 10,145B（v2.1.1+ 合并 sidecar：prompt 3147 chars / parameters 提交事实）。
- ffprobe + sidecar 9 项断言 **ALL PASS**：duration=45.042s∈[43,47]；1280×720 短边720；
  h264 + aac 音频流；task_id 一致；model_used=happywan；prompt 非空；duration=45；
  usage={duration:45.0, SR:720, fps:24, ratio:16:9, output_video_duration:45.0, input_video_duration:0.0,
  dynamic_range:sdr, video_count:1}。
- 网盘配对 prompt.md 已生成：out/seg-05-prompt.md（11,723B，逐字校验 3147 chars；out/build_prompt_md_seg05.py）。
- commit 2b537ea（提交节，1 file +39/-1）。

### 网盘归档（验收⑤，部分完成：小文件 PASS，成片回源失败待降级）
- **小文件直传成功**（19:16:38，5.1s，61.29KB）：`/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-05/`
  已有 `prompt.md`(11.45KB) + `seg-05.json`(9.91KB) + `seg-05_lastframe.jpg`(39.94KB)，pcs.sh ls 已验证。
- **成片 seg-05.mp4 离线回源三连败**（均 file_size≠期望 43445617，pcs.sh ls 确认无落盘文件）：
  1) task 6844272383：poll25 status=1 0/0B → file_size=1（错误页/假完成，seg-01-v2 同因）；
  2) task 6844275156：poll12 status=5 file_size=1；
  3) task 6844279587：poll8 file_size=2,287,100（部分回源截断）。日志 out/seg-05-offline*.log。
- **布点保留**（勿删）：`/var/www/media-temp/2441ea8bcdc060336af8f6087b4c1986/seg-05.mp4`
  HEAD 200 content-length=43445617 video/mp4（19:21 验证）。HTTPS 直链：
  https://wuhoo.shanavasa.click/media-temp/2441ea8bcdc060336af8f6087b4c1986/seg-05.mp4
- **降级动作（待 T10/编排者/用户）**：本卡不发微信。用户自行下载直链后放
  `/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-05/seg-05.mp4`，或编排者另建卡续试 cloud_dl
  （重添加前先 list_task 按 source_url token 查重；不 OCR 验证码）。布点保留到用户确认收到再清。
- hotspot: docs/gushi-chuanyue-video/report.md — T6新/T7/T8/T9 四卡并行追加段节，
  只 append/锚点 patch，勿整文件重写。

### 网盘成片续试与 BLOCK（19:28–19:33）
- 第 4 次尝试（新布点 token 6342dfbbba20e2a6fa54d4604cbf70fd）：offline_deliver 调 add_task 时
  响应非 JSON（JSONDecodeError，已知 httpx 解压坑）；按坑表先 list_task 按 token 查重——
  list_task 仅返回 1 条旧任务（6844279587），第 4 次**未**建任务；随后 3 次重试 add_task
  均返回 **HTTP 404「页面不存在」**（百度 add_task 端点被风控/限流），停止重试不硬撞。
- 复查 task 6844279587（第 3 次）：list_task 显示仍 status=1；轮询 19:30:55–19:33:23
  下载从 1.15MB 爬升到 2,287,099/2,287,100B 后停住——百度侧把回源只收到的 2.28MB
  当成了 file_size，即便完成也只是截断文件，不可用（nginx HEAD 端 content-length 正确
  43445617，问题在百度回源连接被截断）。
- 结论：成片 cloud_dl 共 4 次未成（3 个 task + 1 次端点 404 风控）。按卡面降级条款
  「风控/3 次失败 → 降级发 HTTPS 直链，不 OCR」：本卡不发微信，**kanban_block(needs_input)**
  并把直链交 T10/编排者/用户。**布点保留勿删**（两份）：
  - https://wuhoo.shanavasa.click/media-temp/2441ea8bcdc060336af8f6087b4c1986/seg-05.mp4
  - https://wuhoo.shanavasa.click/media-temp/6342dfbbba20e2a6fa54d4604cbf70fd/seg-05.mp4
  （均 HEAD 200 content-length=43445617 video/mp4，至少保留到用户确认下载或重试成功）
- 解封后重试走法：等一段时间（风控冷却）再 offline_deliver --timeout 420 --interval 10；
  add_task 有响应后 poll 脚本注意 **status=1 时 file_size 可能是阶段性值，勿提前判失败**
  （本次 6844279587 就被 offline_deliver 第 119-122 行 size 检查误杀，实际还在下）。

### RESUME 续点（崩溃/超时恢复用，禁止重新提交视频）
- 已完成：①前置确认 ②verify 24/24 ③提交（task 16343297） ④出片+9 项断言 PASS
  ⑤小文件网盘直传（3 件） ⑥report+commit 549a399。
- 遗留（唯一）：⑤成片 seg-05.mp4 未入网盘（cloud_dl 4 次失败：3 task + add_task 404 风控）。
  降级通道=上列 HTTPS 直链，用户下载后放 `/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-05/seg-05.mp4`
  即完成配对（prompt.md/json/lastframe 已在目录内）；或冷置后重试 cloud_dl。
- 本地成片：`docs/gushi-chuanyue-video/out/seg-05.mp4`（43,445,617B）——24h 后 video_url 过期
  无碍，本地文件一直在，可重新布点回源。
- ⑦微信：本卡不发（T10 统一推送）。

### 前置复核与批量参数锁定（t_a6b9f221，2026-12-25 00:04–00:40 实测）

- **批量分辨率 = 720P**（无 1080P 拍板记录）。出处：本报告「批量批准与分辨率」节（T5b，L262–263）原文：
  > 用户已批准自查通过后批量生产其余段；分辨率未另行拍板 → 按默认 **720P**（≈¥27/条）。
  seg-02/03/04 各节前置均复用 720P。
- **网盘日期目录 = gushi-chuanyue-20261224**；seg-05 归档全路径
  `/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-05/`。出处：第七节「网盘配对归档」（L205–207）原文：
  > 路径：**`/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-01/`**（后续卡复用目录名
  > `gushi-chuanyue-20261224`；`upload_deliverable.py` 用 `--name gushi-chuanyue --date "20261224/seg-0N"`
  > 组合出该结构，T6 照抄）
- **verify**：`python3.11 verify.py --seg 5` → **24/24 PASS，exit=0**（00:04 首检与落盘前终复核均全 PASS；
  完整输出存本卡 kanban comment 与 out/seg-05-precheck-verify.log；含五公理+村童特例「两个村童/不是诗人」+
  诗文逐字「挑促织」+6 镜时间戳 [(0,7),(7,11),(11,18),(18,34),(34,39),(39,45)]+「图2」负向断言）。
- **student.jpg**：存在且可读，196,210B，JPEG 1080×1320 RGB（file+PIL load 实测），短边 1080≥720；
  唯一参考图=@图1，老师文本锁定无照片，未新增老师参考图。
- **.gitignore 实测**（`git check-ignore -v`）：out/seg-05.mp4 → `.gitignore:2:out/`；
  assets/student.jpg → `.gitignore:3:assets/*.jpg`；另排除 assets/*.jpeg、assets/*.png、*.mp4。
  照片/成片不进 git。
- **seg-01–04 完成节盘点（00:40 复核，全部在档）**：seg-01 ✓（第七节试产+seg-01-v2 重产，出片 PASS）；
  seg-02 ✓（「出片与验收」PASS）；seg-03 ✓（「出片与断言」PASS）；
  seg-04 ✓（「出片与断言（验收④，PASS，2026-12-25 00:37 实测）」：T8 run 48 新 task 388c098b
  00:36 SUCCEEDED，out/seg-04.mp4 39,812,918B，ffprobe 45.041667s/1280×720/h264+aac 全 PASS）。
  本卡落盘时（00:07）seg-04 曾暂缺（旧 task c6f9d051 配额 FAILED），有界等待约 33 分钟至 T8 落盘，不绕闸。
- **重要事实（防重复提交）**：seg-05 成片已在盘——task 16343297-f1f9-4ad2-85e5-2862b2bf6bbf
  （12-24 18:51:04 提交→19:00:18 SUCCEEDED），out/seg-05.mp4 43,445,617B
  （45.042s/1280×720/h264+aac，9 项断言 ALL PASS）。分解子卡 t_009a100e「提交 seg-05 生成任务」
  为 auto-decomposer 基于 T9 原始卡面的陈旧分解（未读 T9 comment 线程），**禁止重新提交视频**
  （T9 RESUME 明令；重提白烧 ~¥27 配额并产生重复 task）。
- **seg-05 网盘归档亦已完成**（00:32 pcs.sh ls 实测）：`/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-05/`
  含 4 文件：prompt.md 11.45KB / seg-05.json 9.91KB / **seg-05.mp4 41.43MB（12-24 20:25:09 落盘）** /
  seg-05_lastframe.jpg 39.94KB——12-24 晚 cloud_dl 风控已解除，成片 20:25 回源成功。
  seg-05 已无任何生产/归档遗留动作；t_009a100e 只应做「核对既有事实+交接收尾」，
  不得调用 gen_video.py 提交（已在该卡 comment 两次警示）。

### 提交子卡收尾核对（t_009a100e，2026-12-25 00:53 实测，零 API 调用）

- **卡面定性**：本卡「提交 seg-05 生成任务」为 auto-decomposer 基于 T9 原始卡面的陈旧分解
  （未读 T9 comment 线程与 RESUME 续点）。提交动作实际已于 12-24 完成；按 T9「禁止重新提交视频」
  明令与前置卡两次警示，本卡未调用 gen_video.py（零配额消耗），改为核对既有事实后收尾。
- **核对结果（全部与在档记录一致）**：
  1. task_id = **16343297-f1f9-4ad2-85e5-2862b2bf6bbf**，提交时间 **2026-12-24 18:51:04**，
     model=happywan（无回退）/ reference 单照片@图1=student.jpg / 720P / 16:9 / duration=45 /
     audio=true / return_last_frame=true，prompt=segments/seg-05-ye-shu-suo-jian.txt，
     输出 out/seg-05.mp4——上方「提交（验收③）」节已在档（commit 2b537ea）。
  2. 本地产物实测（ls）：out/seg-05.mp4 **43,445,617B** + out/seg-05.json 10,145B +
     out/seg-05_lastframe.jpg 40,896B（均 12-24 19:01 落盘）；sidecar 的 task_id /
     model_used=happywan / usage 与报告一致；ffprobe+sidecar 9 项断言 ALL PASS 记录在
     「出片与验收」节（19:00:18 SUCCEEDED）。
  3. 网盘归档实测（00:53 pcs.sh ls + meta）：`/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-05/`
     4 文件齐全（prompt.md 11.45KB / seg-05.json 9.91KB / seg-05.mp4 41.43MB /
     seg-05_lastframe.jpg 39.94KB）；**seg-05.mp4 精确字节 43,445,617 与本地一致**，
     md5=a470674904b8142d782a865d01a74c87，落盘时间 2026-12-24 20:25:09
     （cloud_dl 风控解除后回源成功，与前置卡 00:32 ls 结论互证）。
  4. git：report.md 无未提交改动（最近相关 commit 4868e9f / 29443ba）。
- **验收⑤状态更新**：上方「网盘归档（部分完成）」与「RESUME 续点」所记「唯一遗留=成片未入网盘」
  已于 12-24 20:25 消除（历史小节保留不改写，以本节为准）。seg-05 七条验收：①–⑥ 全部 PASS，
  ⑦ 本卡未发微信（T10 统一推送）。task_id/video_url 24h 下载归档约束已满足（12-24 当天完成）。
- **下游子卡指引（防重复执行）**：t_b8aaca80「续查下载+ffprobe 校验」与 t_ca8e7749「网盘配对归档」
  同为陈旧分解，其动作已分别于 12-24 19:01 / 20:25 完成——应只核对既有事实后收尾：
  禁止 gen_video.py --task-id 重新下载（会覆盖本地成片与 sidecar），禁止重新上传/离线回源
  （同名重复会落 seg-05(1).mp4，删除需用户授权；add_task 连打会升级风控）。
  t_1cdd19a4「收尾台账」为有效工作，照卡面用既有事实补齐 7 条验收证据即可。
- 本节落盘 commit 见 git log（仅 report.md 文本，锚点 append，遵守 hotspot 纪律）。

### 下载校验子卡复测（t_b8aaca80，2026-12-25 01:02 实测，零 API 调用）

- **卡面定性**：本卡「有界续查下载 out/seg-05.mp4 并 ffprobe 校验」为 auto-decomposer 陈旧分解——
  下载动作已于 12-24 19:01 完成（续查#1 一次成功，见「出片与验收」节）。按上游 t_009a100e 警示
  与 T9「禁止重新提交视频」明令，**未调用 gen_video.py --task-id**（24h 窗口至 12-25 18:51 仍在期内，
  盲跑会真的重下并覆盖本地成片与 sidecar，白耗 API），改为本地复测既有产物后收尾。
- **ffprobe 本地复测（01:02，零 API）**：`ffprobe -v error -show_entries format=duration -show_streams out/seg-05.mp4`
  → format duration=**45.041667s ∈ [43,47] PASS**；视频流 **1280×720**（短边 720=批量分辨率 720P，
  出处「批量批准与分辨率」节 L262–263）h264 **PASS**；**音频流存在**（codec_type=audio，aac，
  duration=45.041s）**PASS**。三项指标与「出片与验收」节在档值完全一致。
- **sidecar 核对**：out/seg-05.json（10,145B）task_id=**16343297-f1f9-4ad2-85e5-2862b2bf6bbf**
  与「提交（验收③）」节一致；model_requested=model_used=**happywan**（无回退）；
  usage={duration:45.0, SR:720, fps:24, ratio:16:9, video_count:1, output_video_duration:45.0,
  input_video_duration:0.0, dynamic_range:sdr}；sidecar bytes=43445617 与 ls 实测一致。
- **文件在盘**：out/seg-05.mp4 **43,445,617B**（12-24 19:01 落盘，本次未覆盖未改动）。
- **结论**：卡面验收全达标——三项 ffprobe 指标全 PASS + sidecar 含 task_id/usage 且与报告一致，
  证据已在档（「出片与验收」节 commit 2b537ea/419c7b6 + 本节 append）。24h 下载归档约束已于
  12-24 当天满足（网盘成片 20:25:09 落盘，见「提交子卡收尾核对」节）。本卡完成后释放下游
  t_ca8e7749（归档，已完成勿重传）与 t_1cdd19a4（台账收尾，有效工作）。

### 归档子卡收尾核对（t_ca8e7749，2026-12-25 01:10 收尾实测，零上传/零 API 调用）

- **卡面定性**：本卡「网盘配对归档 seg-05 prompt.md + 成片并 ls 验证」为 auto-decomposer 陈旧分解——
  归档动作已于 12-24 完成（小文件 19:16:38 直传落盘；成片 20:25:09 cloud_dl 风控解除后回源成功，
  见「提交子卡收尾核对」节）。按上游 t_009a100e 警示 comment 与本节指引，**未重新上传、未重新
  离线回源**（同名重复会落 seg-05(1).mp4，删除需用户授权；add_task 连打会升级百度风控），
  改为新鲜 ls + meta + md5 三重核对后收尾。
- **ls 实测（本 run 新鲜执行）**：`pcs.sh ls /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-05/` → 4 文件：
  prompt.md 11.45KB（12-24 19:16:38）/ seg-05.json 9.91KB（19:16:38）/
  **seg-05.mp4 41.43MB（20:25:09）** / seg-05_lastframe.jpg 39.94KB（19:16:38）。
  **prompt.md 与 seg-05.mp4 同目录配对齐全、大小均非 0 → 卡面验收标准 PASS**。
- **meta 精确字节 + md5 双向核对**：
  - seg-05.mp4：size=**43,445,617**，md5=**a470674904b8142d782a865d01a74c87**，fs_id=967228353074643
    ——与本地 `md5sum out/seg-05.mp4` 实测逐字一致（字节数亦一致）；
  - prompt.md：size=**11,723**，md5=**a7f5916420bce7240e0b7984a81e5f5d**，fs_id=1061029960663364
    ——与本地 `md5sum out/seg-05-prompt.md` 实测逐字一致。该文件即由
    segments/seg-05-ye-shu-suo-jian.txt 转存的自包含 prompt.md（build_prompt_md_seg05.py 构建，
    11,723B / 提示词逐字 3147 字符，T9 run44 已断言）。
- **所用方式（历史事实，本 run 零写操作）**：小文件（prompt.md / seg-05.json / 尾帧）=直传；
  成片 seg-05.mp4 = **offline cloud_dl 回源**（布点 /var/www/media-temp/2441ea8bcdc060336af8f6087b4c1986/
  → 百度国内节点回源，12-24 20:25:09 落盘）。
- **结论**：seg-05 无任何归档遗留；证据已落本节并 commit（仅 report.md 文本，锚点 append）。
  本卡完成后释放下游 t_1cdd19a4（台账收尾，有效工作）与根卡 t_c98a6f52（T9）。

### 台账收尾：7 条验收标准逐条证据（t_1cdd19a4，2026-12-25 01:22–01:26 实测，零 API/零配额/零微信）

- **卡面定性**：本卡为 T9 分解的台账收尾（有效工作，非陈旧分解）。生产/下载/归档动作均已于
  12-24 完成（见上方各节）；本 run 只对既有产物做新鲜复核（verify / ffprobe / sidecar / 网盘 ls /
  直链 HEAD / kanban comment 线程），未调用 gen_video.py、未上传/回源、未发微信。
  未运行 retry_pan_archive.py（该脚本含 add_task 写操作与 DONE 时微信通知，属 cron 通道，非本卡职权）。

**7 条唯一验收标准逐条判定（7/7 全 PASS）**：

| # | 验收标准 | 判定 | 证据摘要（本 run 新鲜实测，历史证据注明出处） |
|---|---|---|---|
| ① | 前置确认：seg-01–04 完成节 / assets/student.jpg / .gitignore 排除 out/ 与照片 | **PASS** | 完成节全在档（全文复核）；student.jpg 196,210B JPEG 1080×1320；git check-ignore 双命中（详见下） |
| ② | `python3.11 verify.py --seg 5` exit=0（收尾再跑一次） | **PASS** | 本 run 01:22 新鲜执行：24/24 PASS，FAIL 0，exit=0 |
| ③ | --submit-only 的 task_id 已落盘 + comment | **PASS** | submit.log + sidecar + report 提交节（commit 2b537ea）+ T9 根卡 18:56 comment 原文含 task_id |
| ④ | ffprobe 时长 43–47s / 短边=批量分辨率 / 含音频流；sidecar 含 task_id/usage | **PASS** | 本 run 01:22 复测：45.041667s / 1280×720 短边 720=720P / h264+aac；sidecar task_id/usage 齐全一致 |
| ⑤ | 网盘日期目录/seg-05/ 内 prompt.md+成片，BaiduPCS-Go ls 已验证 | **PASS** | 本 run 01:24 新鲜 ls：4 文件配对齐全（mp4 41.43MB @12-24 20:25:09）；父卡 meta 字节+双向 md5 一致 |
| ⑥ | report.md seg-05 节 + git commit（仅文本） | **PASS** | 本节即台账；git add 仅 report.md，commit hash 见 git log；提交前 status 复核无二进制暂存 |
| ⑦ | 本卡未发微信 | **PASS** | 本 run 零 hermes send/微信通道调用；汇总推送由 T10（t_6eb0bf45）统一执行 |

**逐条证据展开**：

- **① 前置确认**：
  - seg-01–04 完成节全在档（本 run 全文复核，节名定位）：seg-01=第七节试产「成片验证（验收标准⑤，全 PASS）」
    + seg-01-v2 重产节「出片与断言（验收④，PASS）」；seg-02=「出片与验收（验收④，PASS，19:28 实测）」；
    seg-03=「出片与断言（验收④，PASS）」；seg-04=「出片与断言（验收④，PASS，2026-12-25 00:37 实测）」。
    与前置卡 t_a6b9f221 00:40 盘点结论互证。
  - assets/student.jpg：本 run ls+file 实测 196,210B、JPEG 1080×1320（短边 1080≥720）；
    老师文本锁定无照片，media 仅 1 张 @图1。
  - .gitignore：本 run `git check-ignore -v` 实测 out/seg-05.mp4 → `.gitignore:2:out/`；
    assets/student.jpg 与 student-original.jpg → `.gitignore:3:assets/*.jpg`；另排除 assets/*.jpeg|png、*.mp4。
- **② verify 收尾再跑**：`env -u PYTHONPATH python3.11 verify.py --seg 5`（01:22）→
  「总计 24 项检查：PASS 24，FAIL 0；结论：全 PASS」，verify_exit=0。含五公理关键词、村童特例
  「两个村童/不是诗人」、诗文逐字「知有儿童挑促织」、6 镜时间戳 [(0,7),(7,11),(11,18),(18,34),(34,39),(39,45)]、
  「图2」负向断言。python 走 terminal 的 python3.11 并剔除 PYTHONPATH（遵卡面环境条款）。
- **③ task_id 落盘 + comment**：task_id=**16343297-f1f9-4ad2-85e5-2862b2bf6bbf**（12-24 18:51:04 提交）。
  落盘三处：out/seg-05-submit.log 原文「Task submitted: 16343297-f1f9-4ad2-85e5-2862b2bf6bbf
  (model_used=happywan)」（本 run cat 复核）；sidecar out/seg-05.json task_id 一致（本 run python3.11 读取）；
  report「提交（验收③，PASS）」节（commit 2b537ea）。comment 两处：T9 根卡 t_c98a6f52 comment 线程
  12-24 18:56 条原文含 task_id 与全参数（本 run kanban_show 复核）；提交子卡 t_009a100e 收尾核对 comment（00:59）。
- **④ ffprobe + sidecar（本 run 01:22 新鲜复测，零 API）**：
  - format duration=**45.041667s ∈ [43,47] PASS**；size=43,445,617B 与 ls 实测一致；
  - 视频流 **h264 1280×720**，短边 720=批量分辨率 **720P**（出处：T5b「批量批准与分辨率」节 L262–263，
    用户批准批量、分辨率未另行拍板按默认 720P）**PASS**；
  - **音频流 aac 存在 PASS**；
  - sidecar out/seg-05.json：task_id 一致｜model_requested=model_used=happywan（无回退）｜
    usage={duration:45.0, SR:720, fps:24, ratio:16:9, video_count:1, output_video_duration:45.0,
    input_video_duration:0.0, dynamic_range:sdr}｜submit 18:51:03.862 → end 19:00:18.408｜prompt 3147 chars。
- **⑤ 网盘配对归档（本 run 01:24 新鲜 ls）**：`/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-05/` 4 文件：
  prompt.md 11.45KB（12-24 19:16:38）/ seg-05.json 9.91KB / **seg-05.mp4 41.43MB（20:25:09）** /
  seg-05_lastframe.jpg 39.94KB → prompt.md+成片配对齐全 **PASS**。精确字节与 md5 由父卡 t_ca8e7749
  01:10 meta 双向核对：mp4=43,445,617B / a470674904b8142d782a865d01a74c87；prompt.md=11,723B /
  a7f5916420bce7240e0b7984a81e5f5d，均与本地 md5sum 逐字一致（commit e4dddd3）。
- **⑥ report + commit（仅文本）**：本节为 seg-05 台账收尾记录；git add 仅
  docs/gushi-chuanyue-video/report.md，commit hash 见 git log（两段式避免「报告记录自身 hash」循环依赖）；
  提交前 git status 复核无照片/成片/out/ 产物被暂存（.gitignore 双命中已在①实测）。
- **⑦ 未发微信**：本 run 零微信调用；批量汇总推送由 T10（t_6eb0bf45）统一执行。

**结论行：seg-05 完成（7/7 PASS）/ 批量 5 段生产侧全部完成。**
5 段（seg-01 以精修版 v2 为最终交付版）全部出片且本地验收 PASS——6 个本地成片全在盘、ffprobe 全 PASS
（本 run ls 复核字节数与在档记录一致）。**归档侧如实区分**：seg-01（原版）与 seg-05 网盘配对完整；
seg-01-v2 / seg-02 / seg-03 / seg-04 的成片 mp4 仍待回源入库（百度 cloud_dl 写接口风控；
cron `gushi_pan_retry.sh`（no-agent，每 30min）自动重试中，本 run 01:22 查 state：runs=1 /
last_run 00:49:40 / risk=true / 无 DONE 标志）。4 条降级直链本 run HEAD 全部 200 且
content-length 与本地字节逐字一致（见下表），按技能「直链即交付」口径本身即合格交付。
**汇总推送由 T10（t_6eb0bf45）统一执行，本卡未发微信。**

**批量 5 段归档目录与 task_id 索引（供 T10 直接引用；网盘根=/wuhoo-assets/视频/gushi-chuanyue-20261224/）**：

| 段/诗 | task_id | 本地成片（字节） | 网盘子目录 | 归档状态（本 run 01:24 ls） | 降级直链（本 run HEAD 200 实测） |
|---|---|---|---|---|---|
| seg-01《山行》原版 | 194bb551-fcd5-4858-8665-e9bd8b9cc368 | out/seg-01.mp4（43,872,808） | seg-01/ | ✅ 完整 4 文件（sha256 回传校验一致 0a7d0aaa…；7 天分享 https://pan.baidu.com/s/1fIBabKDI94xprpG4phg4HA?pwd=7ba3） | 无需（已入库） |
| seg-01-v2《山行》精修最终版 | b7f684da-2260-4c04-baee-a1b10571f975 | out/seg-01-v2.mp4（39,375,666） | seg-01-v2/ | ⏳ 小文件 3 件齐，mp4 待回源 | https://wuhoo.shanavasa.click/media-temp/1698b95a8a5843dcb97f0871ad28e03d/seg-01-v2.mp4 |
| seg-02《望天门山》 | 5423cf92-d924-4362-9645-7b7e29d110e2 | out/seg-02.mp4（44,625,743） | seg-02/ | ⏳ 小文件 3 件齐，mp4 待回源 | https://wuhoo.shanavasa.click/media-temp/473ca15968f005b8c53f062f92183c91/seg-02.mp4 |
| seg-03《饮湖上初晴后雨》 | 79cc87f8-b155-42ac-92b1-94ecdb5b0fa0 | out/seg-03.mp4（43,528,421） | seg-03/ | ⏳ 小文件 3 件齐，mp4 待回源 | https://wuhoo.shanavasa.click/media-temp/613ce1bc40f9f2f8077b8ba5ec53772f/seg-03.mp4 |
| seg-04《望洞庭》 | 388c098b-9418-46c1-8311-9a8934f72942（旧 c6f9d051 配额 FAILED 作废） | out/seg-04.mp4（39,812,918） | seg-04/ | ⏳ 小文件 3 件齐，mp4 待回源 | https://wuhoo.shanavasa.click/media-temp/c17ebdb294dd4d8ab3d1c383ac8a2aaf/seg-04.mp4 |
| seg-05《夜书所见》 | 16343297-f1f9-4ad2-85e5-2862b2bf6bbf | out/seg-05.mp4（43,445,617） | seg-05/ | ✅ 完整 4 文件（md5 a470674904b8142d782a865d01a74c87 双向一致） | 无需（已入库；旧布点 2441ea8b/6342dfbb 留待 T10/用户确认后清理） |

- 索引备注 1：seg-04 直链以 retry_pan_archive.py 登记的 token **c17ebdb2…** 为准（本 run HEAD 200、
  content-length=39,812,918 实测）；上方 RESUME v4 所记 079c382b… 为旧布点 token，已被新布点替代。
- 索引备注 2：待回源 4 段的入库由 cron gushi_pan_retry.sh 自动续试（meta 查重防重复、404 即停不连打、
  全部入库写 DONE 并微信通知——该通知属 cron 通道，与本卡「不发微信」无涉）；T10 汇总时若仍未入库，
  按「直链即交付」把上表直链随汇总推送给用户即可，无需阻塞。
- 索引备注 3：seg-01 最终交付口径=精修版 v2（用户 T5b 拍板重产）；原版完整归档仅供对比，
  T10 推送审核应以 v2 为准（v2 两处逻辑修复：课堂朝向统一/诗人唯一+片尾无古代人物）。
- hotspot: docs/gushi-chuanyue-video/report.md — 本节为锚点 append（t_ca8e7749 节末与 seg-03 节之间），
  未整文件重写，遵守四卡并行期既定纪律。

---

## seg-03《饮湖上初晴后雨》批量（T7，2026-12-24，任务卡 t_73477064）

### 前置确认（验收①②，PASS，含并行偏差记录）
- `verify.py --seg 3`：**22/22 全 PASS，exit=0**（含 T5b 五公理断言；时间戳
  [(0,7),(7,11),(11,18),(18,34),(34,39),(39,45)]；后两句「」出现 3 次；负向「图2」不出现）。
- assets/student.jpg 1080×1320 RGB（短边 1080≥720）；老师文本锁定无照片，media 仅 1 张 @图1。
- .gitignore 排除 out/、assets/*.jpg|jpeg|png、*.mp4 ✓。
- **并行偏差记录**：卡面「seg-02 已产」为串行链旧表述；编排者 18:39 unlink 父链改 T6–T9 并行。
  开工时 seg-01（T5）+ seg-01-v2（T5c）完成节在档；seg-02 由 T6（t_1db6a15c）并行生产中
  （18:45 已提交 task 5423cf92 落 RESUME 节）。按并行拍板继续，不阻塞等兄弟卡。
- 批量分辨率：**720P**（T5b 记录：用户批准批量、分辨率未另行拍板按默认）。
- prompt=精修版 segments/seg-03-yin-hu-shang-chu-qing-hou-yu.txt（8429B，T5b commit ee07d75）：
  苏轼（宋·深蓝直裰+东坡巾，不饮酒儿童受众）文本锁定；镜头3晴日潋滟→镜头4中段转雨空蒙，
  对应诗题「初晴后雨」；诗文/时间戳/台词逐字未动。

### 提交（验收③，PASS）
- **task_id：`79cc87f8-b155-42ac-92b1-94ecdb5b0fa0`**，提交时间 2026-12-24 **18:53:31 CST**。
- model_used=happywan（标准版，无回退；happywan-prime 404 未尝试）。
- 参数：reference_task_type=reference｜720P｜16:9｜duration=45｜audio=true｜watermark=false｜
  return_last_frame=true｜media=assets/student.jpg（唯一 @图1）。
- 提交 sidecar `out/seg-03.json` 已落盘（v2.1.1 提交事实：prompt 全文+parameters+submit_time）。

### 出片与断言（验收④，PASS）
- 续查历程：提交 18:53:31 → 续查#1 18:55→19:13 有界 540s 超时（任务仍 RUNNING；四卡并行排队拉长）
  → 续查#2 19:22→19:26 **SUCCEEDED 并下载成功**（约 33 分钟总耗时；seg-01 单卡时约 11.5 分钟）。
- **out/seg-03.mp4**：43,528,421 B（41.5MB），ffprobe **duration=45.042s** ∈[43,47] PASS；
  **1280×720** 短边 720 PASS；**h264 + aac**（含音频流）PASS；fps=24。
- 尾帧 out/seg-03_lastframe.jpg 47384B（return_last_frame）；sidecar out/seg-03.json 合并正确
  （model_used=happywan、prompt 逐字 2991 字、parameters 全、usage={duration:45.0,SR:720,
  fps:24,ratio:16:9,video_count:1,output_video_duration:45.0,input_video_duration:0.0,dynamic_range:sdr}）。
- 网盘配对 prompt.md 已生成 out/seg-03-prompt.md（11100B，精修版 prompt 逐字内嵌）。

### 网盘归档（验收⑤，部分完成：小文件 PASS，成片回源被风控阻断）
- **小文件直传成功**（19:28 前落盘）：`/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-03/` 已有
  `prompt.md`(10.84KB) + `seg-03.json`(9.48KB) + `seg-03_lastframe.jpg`(46.27KB)，pcs.sh ls 已验证。
- **成片 seg-03.mp4 离线回源失败**：
  1) task 6844278901：poll18 status=5 file_size=1（错误页/假完成，seg-01-v2/seg-05 同因）；
  2) 重试 add_task（offline_deliver.py 第2次 + 自定义 cloud_dl_retry.py 4 次 + 19:39 单探针）共 6 次
     均 **HTTP 404「页面不存在」HTML**(len=7234) —— 云端风控/离线额度拦截，add_task 已不可用
     （list_task/query_task 读接口仍正常，list_task 查重确认无新建重复任务；非 vcode -19）。
- **布点保留**（勿删）：`/var/www/media-temp/613ce1bc40f9f2f8077b8ba5ec53772f/seg-03.mp4`
  HEAD 200 video/mp4。HTTPS 直链：
  https://wuhoo.shanavasa.click/media-temp/613ce1bc40f9f2f8077b8ba5ec53772f/seg-03.mp4
- **降级动作（待 T10/编排者/用户）**：本卡不发微信。用户自行下载直链后放
  `/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-03/seg-03.mp4`；或编排者另建卡/次日风控解除后续试
  cloud_dl（重添加前先 list_task 按 token 查重；不 OCR 验证码）。布点保留到用户确认收到再清。
- 时间预算：本 run 18:40 起，max-runtime 3600s，19:40 前后到墙，故 3 次 cloud_dl 用满后先 block 交接。

### RESUME 续点（崩溃/超时恢复用，禁止重新提交视频）
- 已完成：①前置 ②verify 22/22 ③提交 ④出片+ffprobe/sidecar 断言 PASS ⑤小文件网盘直传 ⑥本节+commit。
- 遗留：⑤成片 seg-03.mp4 离线回源失败（cloud_dl 假完成 + add_task 404 风控），本地成片
  out/seg-03.mp4（43,528,421B）完好，短链布点保留中。
- 下一步：风控解除后重试 cloud_dl（--timeout 420 --interval 10，先 list_task 查重）→ `pcs.sh meta`
  核 size=43528421 → 清布点 → 本节更新 → commit → kanban_complete；仍败 → 降级交用户直链/T10。
- ⑦微信：本卡不发（T10 统一推送）。
- hotspot: docs/gushi-chuanyue-video/report.md — T6新/T7/T8/T9 四卡并行追加段节（本卡只 append）。

---

## seg-04《望洞庭》批量生产（T8，2026-12-24，任务卡 t_0837973c，720P）

### 前置验证（验收①②，PASS，含并行偏差记录）
- `verify.py --seg 4`：**22/22 全 PASS，exit=0**（诗文逐字/6镜时间戳 [(0,7),(7,11),(11,18),(18,34),(34,39),(39,45)]/
  台词/五公理关键词/「图2」负向；易错字「遥望洞庭山水**翠**」已锁定）。
- assets/student.jpg 存在（1080×1320，短边≥720）；老师文本锁定无照片，media 仅 1 张 @图1。
- .gitignore 排除 out/、assets/*.jpg|jpeg|png、*.mp4 ✓。
- **并行偏差记录**：卡面「seg-01–03 已完成」为串行链旧表述；编排者 18:39–18:41 主动 unlink 父链，
  T6新(seg-02)/T7(seg-03)/T8(seg-04)/T9(seg-05) 并行生产（happywan 并发上限 5，当前 4 任务在跑）。
  开工时 report.md 已含 seg-01/seg-01-v2/seg-02/seg-03/seg-05 提交节；seg-02/03 完成节由兄弟卡
  并行补全，本卡收尾时复核验收①。按并行拍板继续，不阻塞等兄弟卡。
- 批量分辨率按 report.md「批量批准与分辨率」节拍板：**720P**（≈¥27/条）。

### 提交（验收③，PASS）
- **task_id：`c6f9d051-c468-4a21-8fb4-815f4ba131d7`**，提交时间 **2026-12-24 18:56:19 CST**。
- model_requested=model_used=**happywan**（无回退；happywan-prime 404 禁用，未触碰）。
- 参数：reference_task_type=reference｜720P｜16:9｜duration=45｜audio=true｜watermark=false｜
  return_last_frame=true｜media=assets/student.jpg（唯一 @图1）。
- prompt=segments/seg-04-wang-dongting.txt 精修版全文（2906 字符，逐字提交，happywan 无 prompt_extend）；
  诗人=刘禹锡（唐·圆领袍+幞头）文本锁定。
- 提交 sidecar `out/seg-04.json` 已落盘（v2.1.1 提交事实：prompt 全文+parameters+submit_time）；
  提交日志 out/seg-04-submit.log。输出目标 out/seg-04.mp4（+ out/seg-04_lastframe.jpg 尾帧）。

### RESUME 续点（崩溃/超时恢复用，禁止重新提交视频）
- 已完成：①前置 ②verify ③提交（本节+kanban comment+commit）。
- 下一步：有界续查下载（≤3次，每次 --max-wait 540）→ ffprobe/sidecar 断言④ →
  网盘配对归档⑤（/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-04/，--offline；
  upload_deliverable.py --name gushi-chuanyue --date "20261224/seg-04"）→ 本节补全+commit⑥。
  ⑦本卡不发微信（T10 统一推送）。
- 续查命令：`python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-video-generation/gen_video.py --task-id c6f9d051-c468-4a21-8fb4-815f4ba131d7 --max-wait 540 --output out/seg-04.mp4`
  （--output 必须与提交一致以合并 sidecar；v2.1.2 轮询瞬断自动重试，poll net error 属正常）。
- task_id/video_url 24h 有效（至 12-25 18:56 前必须下载归档）。
- 网盘坑参照 seg-01-v2 节：cloud_dl 假完成 file_size=1 → list_task 按 source_url token 查重后重试；
  3 次失败 → 降级发 HTTPS 直链给用户，不 OCR；重跑前先 ls 防 (1) 重复文件。
- hotspot: docs/gushi-chuanyue-video/report.md — T6新/T7/T8/T9 四卡并行追加段节（本卡只 append）。

### 续查与配额耗尽记录（19:26 更新，RESUME v2）
- 续查 #1（19:06:55→19:15:53，--max-wait 540）：仍 **PENDING**（排队；同时段 seg-05 已 19:01 出片、
  seg-02 RUNNING），日志 out/seg-04.resume.log。
- 续查 #2（19:23:30 起）：**task FAILED** ——
  `Your token-plan 1-month quota has been exhausted. The quota will reset at 12-24 16:00:00 UTC.`
  （= **12-25 00:00 CST**，4.5 小时后；日志 out/seg-04.resume2.log）。
  FAILED 为终态，未生成不计费；task c6f9d051 作废，**下一 run 须重新提交新任务**（不能续查旧 task_id）。
- sidecar out/seg-04.json 的 status 字段已手工改记 FAILED+quota_exhausted（原脚本未回写失败态）。
- **RESUME v2（下一 run 照此执行）**：
  1. 确认配额已重置（当前 ≥ 12-25 00:00 CST）；report.md 复核 seg-01–03 完成节（验收①）。
  2. `python3.11 verify.py --seg 4` 复核（应仍 22/22）。
  3. **重新提交**（同 seg-04 生产命令，--submit-only，--output out/seg-04.mp4）拿新 task_id →
     立即更新本节 + kanban comment + commit（task c6f9d051 已作废，新 id 覆盖本节记录）。
  4. 有界续查（≤3次，--max-wait 540，v2.1.2 轮询容错）→ ffprobe/sidecar 断言④（43–47s/短边720/h264+aac/含 usage）。
  5. 网盘配对归档⑤ /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-04/（prompt.md+mp4+json+尾帧，
     --offline 离线回源；cloud_dl 假完成 file_size=1 → list_task 查重后重试；3 次失败 → 降级 HTTPS 直链不 OCR）。
  6. 本节补全（验收⑤⑥ PASS 记录）+ git commit 仅文本 → kanban_complete（不发微信，⑦）。

### 重新提交（配额重置后，Run 48，验收③，PASS，2026-12-25 00:09）
- 配额重置确认：FAILED 消息内嵌 reset=12-24 16:00 UTC（=12-25 00:00 CST）；本 run 00:06 唤醒，00:09 提交时已过重置点。
- 复核：verify.py --seg 4 **22/22 PASS exit=0**；prompt 2906 字符逐字未动（「山水翠」×4、刘禹锡文本锁定）；
  report.md 已含 seg-01/01-v2/02/03 完成节（seg-02 19:28、seg-03 19:26 出片，验收①复核 PASS）。
- 旧 FAILED sidecar 留证：`out/seg-04.failed-c6f9d051.json`（status=FAILED, task=c6f9d051）。
- **新 task_id：`388c098b-9418-46c1-8311-9a8934f72942`**，提交时间 **2026-12-25 00:09:27 CST**。
- model_requested=model_used=**happywan**（无回退）；参数同前：reference｜720P｜16:9｜45s｜audio=true｜
  watermark=false｜return_last_frame=true｜media=assets/student.jpg（唯一 @图1）。
- 提交 sidecar `out/seg-04.json` 已重写为新任务提交事实；日志 out/seg-04-submit2.log。
- 24h 有效期：至 **12-26 00:09 CST** 前必须完成下载归档。

### RESUME v3（崩溃/超时恢复用，禁止重新提交视频）
- 已完成：①前置复核 ②verify 22/22 ③重新提交（本节+comment+commit）。
- 下一步：有界续查下载（≤3次，每次 --max-wait 540）→ ffprobe/sidecar 断言④ →
  网盘配对归档⑤（/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-04/，--offline）→ 本节补全+commit⑥ → complete⑦（不发微信）。
- 续查命令：`python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-video-generation/gen_video.py --task-id 388c098b-9418-46c1-8311-9a8934f72942 --max-wait 540 --output out/seg-04.mp4`
  （--output 必须与提交一致以合并 sidecar；poll net error 属 v2.1.2 正常重试）。
- 网盘注意：兄弟卡 seg-01-v2/02/03/05 的 nginx 布点仍保留（等用户/T10），**勿动它们的 token 目录**；
  12-24 晚 add_task 曾被百度风控打成 404 HTML（>10 次连打后全线 404），本 run 距风控已 >4.5h，
  先试一次 --offline；若仍 404/vcode → 立即停手不连打，降级=布点直链记入本节+comment 交 T10 投递（本卡不发微信）。
- **风控已解除旁证（00:16 实测）**：seg-05.mp4（41.43MB）已于 12-24 20:25:09 经 cloud_dl 成功落盘
  /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-05/（网盘 ls 确认）；seg-02/03/01-v2 目录仍只有小文件
  （各自卡等用户/T10，本卡不代处理）。网盘登录态正常（who/quota OK）。

### 有界续查记录（Run 48，task 388c098b）
- 续查#1（00:12→00:22，--max-wait 540）：RUNNING 排队/生成中，超时退出（out/seg-04.resume3.log）。
- 续查#2（00:24→00:33，--max-wait 540）：仍 RUNNING，超时退出（out/seg-04.resume4.log）。
  提交至此时已 24min，与 seg-02 当时 ~35min 出片节奏一致，属 happywan 45s 正常排队，非异常。
- 续查#3（00:34 起，--max-wait 540，最后一次）：日志 out/seg-04.resume5.log。
  若仍超时 → 按等待条款写 RESUME block/schedule（task 仍 RUNNING 则禁止重新提交，续查即可）。
- prompt.md 构建脚本已备好：out/build_prompt_md_seg04.py（含 sidecar 合并断言+ffprobe 断言+逐字校验）。

### 出片与断言（验收④，PASS，2026-12-25 00:37 实测）
- 续查#3（00:34 起）于 **00:36 SUCCEEDED**，00:37 下载完成（提交→出片约 27min，日志 out/seg-04.resume5.log）。
- **out/seg-04.mp4 = 39,812,918 B（38.0MB）**；尾帧 out/seg-04_lastframe.jpg = 48,843 B。
- **ffprobe 断言全 PASS**：format duration **45.041667s ∈ [43,47]**；**1280×720** 短边 720 PASS；
  **h264 + aac**（48000Hz 2ch，含音频流）PASS；fps=24。
- **sidecar out/seg-04.json**（v2.1.1 合并正确）：task_id=388c098b-9418-46c1-8311-9a8934f72942｜
  model_requested=model_used=happywan｜parameters 全（reference/720P/16:9/45/audio/watermark=false/return_last_frame）｜
  usage={duration:45.0, SR:720, fps:24, ratio:16:9, video_count:1, output_video_duration:45.0,
  input_video_duration:0.0, dynamic_range:sdr}｜prompt 2906 字符逐字。
- 计价：usage=45.0s 即 720P ¥0.6/s ≈ **¥27**（Token Plan Credits 计）。
- prompt.md 已生成：out/seg-04-prompt.md（11,209 B，含完整提示词逐字+参数单+重提记录+验收记录）。

### 网盘归档（验收⑤，部分完成：小文件 PASS，成片 add_task 被风控拦截，00:40–00:45）
- 命令：`upload_deliverable.py --type 视频 --name gushi-chuanyue --date "20261224/seg-04"
  --prompt out/seg-04-prompt.md --asset out/seg-04.mp4 --extra out/seg-04.json
  --extra out/seg-04_lastframe.jpg --offline`（日志 out/seg-04-offline.log）。
- **小文件直传 PASS（4.3s）**：/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-04/ 内
  prompt.md（11KB）+ seg-04.json + seg-04_lastframe.jpg 已落盘（上传成功回显路径确认）。
- 布点成功：`https://wuhoo.shanavasa.click/media-temp/079c382b5c1bd01b3273d74d7c86b3f2/seg-04.mp4`
  （HEAD 200，39,812,918 B）；token 目录 /var/www/media-temp/079c382b5c1bd01b3273d74d7c86b3f2 **保留**。
- **成片 cloud_dl add_task 被风控拦截**：响应非 JSON（HTML 错误页）→ offline_deliver.py
  在 r.json() 抛 JSONDecodeError rc=1（与 12-24 晚 seg-02/03/05 同款风控表现）。
- 只读诊断（00:45，scratch/seg04_list_task_diag.py）：list_task HTTP 200 JSON，
  **本 token 任务 0 条** → add_task 未落地（无重复文件风险，但也未回源）。
- 处置：按技能纪律**立即停手不连打**，等 ≥30min 冷却；本 run 预算（3600s 至 ~01:06）不够覆盖冷却
  → kanban_schedule 挂到 **01:25 CST** 唤醒重试。旁证：seg-05 mp4 曾于 20:25 成功落盘（风控间歇性）。

### RESUME v4（下一 run 照此执行；禁止重新提交视频、禁止重跑 upload_deliverable 整脚本）
- 已完成：①前置复核 ②verify 22/22 ③重新提交 task 388c098b ④出片+ffprobe/sidecar 全 PASS
  ⑤小文件（prompt.md/json/尾帧）已落网盘 seg-04/ 目录。
- **唯一缺口：seg-04.mp4（39,812,918 B）成片回源**。布点仍在，直接续用：
  1. 先只读查重：list_task 按 source_url token `079c382b5c1bd01b3273d74d7c86b3f2`
     （可复用 scratch/seg04_list_task_diag.py）；若已有任务 → 直接 query_task 轮询复用，勿重复 add。
  2. 无任务且距上次拦截 ≥30min → 单发 offline_deliver（勿整脚本重跑，prompt.md 会落重复名）：
     `python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-netdisk/scripts/offline_deliver.py
     --url https://wuhoo.shanavasa.click/media-temp/079c382b5c1bd01b3273d74d7c86b3f2/seg-04.mp4
     --save-path /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-04 --name seg-04.mp4
     --size 39812918 --timeout 900`
  3. 成功判据：`[结果] SUCCESS` + `[meta] size=39812918 PASS` + pcs.sh ls 见 seg-04.mp4；
     可选 sha256 回传校验。成功后 sudo rm 本 token 布点目录（**只删自己的，兄弟卡布点勿动**）。
  4. 若仍被风控（HTML/vcode）→ 停手不连打；降级=布点直链记入本节+comment 交 T10 统一投递
     （本卡不发微信），block-needs_input（参照 seg-02 RESUME v3 模式）。
  5. 收尾：本节补全验收⑤⑥ PASS 记录 + git commit 仅文本 + kanban_complete（metadata 带
     task_id/网盘路径/commits；不发微信⑦）。
- 关键路径：out/seg-04.mp4｜out/seg-04.json｜out/seg-04-prompt.md｜out/seg-04_lastframe.jpg｜
  布点 /var/www/media-temp/079c382b5c1bd01b3273d74d7c86b3f2/｜日志 out/seg-04-offline.log。
- task 388c098b 的 video_url 24h 有效（至 12-26 00:09），本地 mp4 已下载，无续查需求。

### RESUME v4 执行记录（Run 53，2026-12-25 01:26–01:50 CST：风控仍活跃，本 run 未发 add_task）
- 唤醒复核（01:26–01:42）：本地 out/seg-04.mp4 = 39,812,918 B 完好；网盘 seg-04/ 目录仍 3 小文件
  （prompt.md 10.95KB / seg-04.json 9.25KB / 尾帧 47.70KB，ls 实证），缺成片；本卡布点
  https://wuhoo.shanavasa.click/media-temp/079c382b5c1bd01b3273d74d7c86b3f2/seg-04.mp4
  HEAD 200，content-length=39812918 精确一致。
- 只读查重（01:41，~/.hermes/cache/scratch/seg04_list_task_diag.py 扩展双 token 版）：
  list_task HTTP 200 JSON，返回 30 条任务，本卡 token 079c382b… 与 cron token c17ebdb2… 均 **0 条落地**
  → 无重复文件风险。旁证：最近成功任务仍是 seg-05（task 6844279587，12-24 19:28 创建），其后任务均 status=5 失败。
- **关键发现：cron 补归档重试已覆盖 seg-04，且刚被风控拦截**——cron job `69b38caa39b1`
  「古诗穿越 mp4 网盘补归档重试」（enabled，每 30min，no_agent）调用 docs/gushi-chuanyue-video/retry_pan_archive.py：
  meta 精确字节查重 → 缺失段逐个 offline_deliver → add_task 404 即停手不连打 → 全部入库写 DONE+微信通知 →
  48 次 run（≈24h）上限后停止并降级直链。out/.pan-archive-state.json：runs=2，last_run=**01:25:23**，
  risk=true（首段 seg-01-v2 即被拦，未到 seg-04）。cron 用的 seg-04 布点 =
  https://wuhoo.shanavasa.click/media-temp/c17ebdb294dd4d8ab3d1c383ac8a2aaf/seg-04.mp4
  （01:41 复核 HEAD 200，39812918B 精确一致；即 out/seg-04-token.txt 所记 token）。
- **决定：本 run 不发 add_task**。依据：①写接口风控是账号级全局，cron 01:25:23 的新鲜 404 是最近拦截事件，
  距今 <30min，RESUME v4 步骤2「距上次拦截 ≥30min」条件不满足；②技能纪律「立刻停手不连打，连续失败会升级风控」，
  cron 已每 30min 探测，手动补打只增加升级风险、无额外收益；③cron 有 meta 查重，风控解除后会自动补入 seg-04，
  本卡只需有界唤醒核验即可收口验收⑤。
- 处置：kanban_schedule 挂 **02:35 CST**（覆盖 cron 01:55/02:25 两 tick 及 4 段全量归档耗时），按下节 RESUME v5 执行。

### RESUME v5（下一 run 照此执行；禁止重新提交视频、禁止重跑 upload_deliverable 整脚本、本 run 后不再 schedule）
1. 先查网盘：`bash ~/wuhoo-workspace/skills/shared/wuhoo-netdisk/scripts/pcs.sh meta "/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-04/seg-04.mp4"`
   - size=39812918 → cron 已补入：`pcs.sh ls` 验证 4 文件齐（prompt.md/seg-04.json/尾帧/seg-04.mp4）→
     本节记验收⑤ PASS（可 list_task 按 token c17ebdb2… 查 cron task_id 留证）→ 验收⑥本节补全 + git commit 仅文本 →
     kanban_complete（metadata 带 task 388c098b/网盘路径/commits；⑦不发微信，T10 统一推送）。
     布点清理：**只删本卡** /var/www/media-temp/079c382b5c1bd01b3273d74d7c86b3f2/（sudo rm）；
     cron 的 c17ebdb2… 布点归 cron/T10 处置，勿动；兄弟卡布点勿动。
2. 未落盘且 cron 进程正在跑（ps aux | grep retry_pan_archive）→ 有界前台等待 ≤900s（每 60s 查一次 meta），
   等到落盘 → 走步骤1收尾。
3. 未落盘、cron 不在跑、且距最近写接口拦截 ≥30min（查 out/.pan-archive-state.json 的 last_run+risk）→
   单发 offline_deliver（本卡布点，命令同 RESUME v4 步骤2，--timeout 900）；
   SUCCESS+meta PASS+ls → 走步骤1收尾（布点仍只删 079c382b…）。
4. 仍被风控（新鲜 404 / 距拦截 <30min）或单发失败 → **停手不连打，降级收口**：
   - 本节记录：双 HTTPS 直链（079c382b… 与 c17ebdb2…，均 HEAD 200 字节核验一致）+ cron 覆盖事实 +
     「直链即交付」（技能持久风控条款：用户接受网盘或下载链接，持久直链即合格交付，不逼用户手动下载再上传）；
   - kanban_comment 交 T10（本卡不发微信）：seg-04 成片 39,812,918B/45.042s/1280×720/h264+aac，
     网盘目录已有 prompt.md+json+尾帧，成片直链×2，cron 69b38caa39b1 风控解除后自动补入并微信通知；
   - git commit 仅文本 → kanban_block(kind=needs_input，reason=风控持续，降级直链交付+cron 自动补归档，待 T10/用户确认)。
   - **不再 schedule**（本 run 为最后一次有界等待；cron 48 次上限≈12-26 01:25 自停并降级通知）。
- 关键路径不变：out/seg-04.mp4｜out/seg-04.json｜out/seg-04-prompt.md｜out/seg-04_lastframe.jpg｜
  布点 /var/www/media-temp/079c382b5c1bd01b3273d74d7c86b3f2/（本卡）与 /var/www/media-temp/c17ebdb294dd4d8ab3d1c383ac8a2aaf/（cron）｜
  cron 状态 out/.pan-archive-state.json｜日志 out/seg-04-offline.log。

### Run 56 收口记录（2026-12-25 02:35–02:40 CST：T10 已收口接受「直链即交付」，本卡生产侧全 PASS，成片回源归 cron）

**唤醒复核（02:35–02:39，全新鲜只读实证，零写接口调用）**：
- 本地 out/seg-04.mp4 = 39,812,918 B 完好（stat）；verify.py --seg 4 = 22/22 PASS exit=0（02:36 实跑）。
- ffprobe 新鲜复测：duration=45.041667s ∈[43,47]；1280×720 短边 720=批量 720P；h264 视频 + aac 音频（48000Hz 立体声）。
- sidecar out/seg-04.json：task_id=388c098b-9418-46c1-8311-9a8934f72942，model_used=happywan，
  usage={duration 45.0, SR 720, fps 24, ratio 16:9, video_count 1, sdr}（合并正确）。
- 网盘 meta：/wuhoo-assets/视频/gushi-chuanyue-20261224/seg-04/seg-04.mp4 → 31066 文件或目录不存在（成片仍未回源）；
  ls 该目录 = 3 小文件（prompt.md 10.95KB / seg-04.json 9.25KB / seg-04_lastframe.jpg 47.70KB，均 00:40 落盘）。
- 双布点直链 HEAD 新鲜核验均 HTTP 200 且 content-length=39812918 与本地字节精确一致：
  - 本卡 https://wuhoo.shanavasa.click/media-temp/079c382b5c1bd01b3273d74d7c86b3f2/seg-04.mp4
  - cron https://wuhoo.shanavasa.click/media-temp/c17ebdb294dd4d8ab3d1c383ac8a2aaf/seg-04.mp4
- cron 69b38caa39b1 [active]「古诗穿越 mp4 网盘补归档重试」每 30min；out/.pan-archive-state.json：
  runs=4，last_run=02:27:23，risk=true，archived=[]（02:27 tick 仍被风控拦截）。
  retry_pan_archive.py 第 33 行显式覆盖 seg-04（cron token c17ebdb2…，size 39812918）；
  48 次 run（≈24h，至 12-26 01:25）上限后写 DONE + 降级直链微信通知；全部入库则写 DONE + 微信通知。
- 距最近写接口拦截（02:27:23）≈12.5min < 30min → RESUME v5 步骤3「单发 offline_deliver」条件不满足；
  按技能纪律「停手不连打防升级风控」，本 run 未发任何 add_task。cron 已每 30min 探测，手动补打无收益。
- 前置①新鲜复核：student.jpg 1080×1320（196210B）存在；.gitignore 排除 out/ + assets/*.jpg/jpeg/png + *.mp4；
  report 含 seg-01（审核结论+精修）/seg-01-v2/seg-02/seg-03 节；prompt「山水翠」锁定 4 处、2906 字符逐字未动。

**关键事实：T10 汇总卡已收口并接受「直链即交付」**——
- T10（t_6eb0bf45）于 02:33:16 commit a403de4「古诗穿越5段全链收口——verify 120/120 + ffprobe汇总 + 5段表 +
  审核结论 + 遗留；网盘 seg-01原版/seg-05完整 + **4段直链即交付**(cron 69b38caa39b1续试) + 总目录永久分享 gs26；
  MemPalace 43de6235 升级 T10 终态；manju v2.2.1 + sync publish 2c66d2c；微信推送 iLink session 外部阻断待重新配对」。
- 本报告「批量 5 段归档目录与 task_id 索引」节已明确指令：「T10 汇总时若仍未入库，按『直链即交付』
  把上表直链随汇总推送给用户即可，**无需阻塞**。」
- 技能 wuhoo-netdisk 持久风控条款：「直链即交付：用户接受『网盘或下载链接』时，持久 media-temp HTTPS 直链
  （content-length 与本地字节核验一致）本身就是合格交付，不必逼用户手动下载再上传。」
- ⇒ RESUME v5 步骤4 的 block 前提「待 T10/用户确认」已消解：T10 已在项目级确认并 commit 收口。
  本卡按已拍板的交付口径如实收口，不再 block 空转、不再 schedule。

**7 条验收标准终态（本 run 新鲜复核）**：
| # | 标准 | 终态 | 证据 |
|---|---|---|---|
| ① | 前置（report 含 seg-01–03 完成节 / student.jpg / gitignore） | PASS | seg-01/01-v2/02/03 节均在 report；student.jpg 1080×1320；gitignore 排除 out/+照片+mp4（02:39 新鲜复核） |
| ② | verify.py --seg 4 exit=0 | PASS | 02:36 实跑 22/22 PASS exit=0 |
| ③ | --submit-only 拿 task_id + report 节 + comment | PASS | task 388c098b（00:09:27 提交，happywan 无回退）；report seg-04 节 + comment 已落（Run 48） |
| ④ | mp4 ffprobe 43–47s/短边720/含音频 + sidecar task_id/usage | PASS | 39,812,918B；45.041667s；1280×720 短边720；h264+aac(48kHz立体声)；sidecar task_id/usage 一致（02:39 新鲜 ffprobe+json） |
| ⑤ | 网盘配对归档 prompt.md+成片 ls 验证 | **直链即交付（项目级已接受）** | 网盘 seg-04/ 已落 prompt.md+json+尾帧（ls 实证）；成片回源被百度持久风控阻断，按 T10 a403de4 收口 + 技能条款 + 本报告索引「无需阻塞」指令，以双持久直链（HEAD200 字节精确一致）为合格交付；cron 69b38caa39b1 风控解除后自动补入网盘并微信通知（48次≈24h 上限后降级直链通知） |
| ⑥ | report 追加 seg-04 节 + git commit（仅文本） | PASS | seg-04 节自 Run 48 起持续补全；本 Run 56 收口节 + commit（仅 report.md 文本，照片/成片不进 git） |
| ⑦ | 本卡不发微信（T10 统一推送） | PASS | 本卡全程零微信；汇总推送归 T10（a403de4 记 iLink session 外部阻断待重新配对，属 T10/编排者遗留，非本卡职责） |

**结论**：seg-04《望洞庭》生产侧全部完成（①②③④⑥⑦ PASS）；⑤ 成片交付按项目级已拍板的「直链即交付」口径收口
（双持久 HTTPS 直链字节核验一致 + cron 后台自动回源），与 T10 a403de4 全链收口一致。本卡 kanban_complete。
布点保留（本卡 079c382b… 与 cron c17ebdb2… 均勿删，是交付直链）；兄弟卡布点勿动。
禁止重新提交视频（本地 mp4 已下载，task 388c098b 已 SUCCEEDED）。

**遗留（归 cron/T10/编排者，非本卡）**：
- 成片网盘回源：cron 69b38caa39b1 每 30min 自动重试，风控解除后补入 seg-04/（及其余 3 段）并微信通知；
  48 次上限（≈12-26 01:25）后写 DONE + 降级直链通知。本卡不再 schedule、不再手动 add_task。
- T10 卡自身 run55 超时（2707s>2700s，gave_up，status=blocked），实质收口已 commit a403de4，
  但 kanban_complete 与微信推送未走完（iLink session 外部阻断）——属 T10/编排者重试/升级范畴，本卡不代处理。

---

## 最终收口记录（2026-12-25 09:48–09:55 CST，用户 12-25 指示执行）

**用户指示（12-25 上午 CLI）**：核对产物、更新卡状态、如果还没成功就不要再生产、完成总结、已有产物尽量上网盘、不行的话给链接。
⇒「直链即交付」口径至此获用户明确确认；4 张 blocked 卡据此全部收口，零生产、零视频 API 调用、零配额消耗。

### 新鲜核验（09:48，全只读）
- verify.py 全量：**120/120 PASS，exit=0**。
- 5 段终版 ffprobe 新鲜复测：全部 45.041667s / 1280×720 / h264+aac；字节 seg-01-v2=39,375,666 / seg-02=44,625,743 / seg-03=43,528,421 / seg-04=39,812,918 / seg-05=43,445,617（与三节汇总表逐字一致）。
- 5 条直链 HEAD 新鲜复核（含 seg-04 双布点）：全部 HTTP/2 200，content-length 与本地字节精确一致。

### 网盘现态（09:47 ls 只读）
- seg-01 原版 ✅ 4 文件、seg-05 ✅ 4 文件（mp4 41.43MB）完整入库。
- seg-01-v2/02/03/04 各 3 小文件（prompt.md/json/尾帧）已入库，成片 mp4 未入。
- 总目录永久分享不变：https://pan.baidu.com/s/1L1qp2uVObTLZIVtt56CQGg?pwd=gs26 （shareID 49581679401）。

### 为何本轮不手动上网盘（纪律判定，非不作为）
- cron 69b38caa39b1 状态（out/.pan-archive-state.json）：runs=18，last_run=**09:41:22**，risk=true，archived=[] ⇒ 百度 cloud_dl 写接口风控仍活跃（新鲜 404）。
- 距最近拦截 <30min，按 wuhoo-netdisk 技能纪律「立刻停手不连打，连续失败会升级风控」⇒ 本收口零 add_task；跨境直传 ≥4MB 硬阻断，39–44MB 成片无直传路径。
- cron 每 30min 继续探测：风控解除即自动补入 4 段并微信通知；48 次上限（≈12-26 01:25）后自停并降级直链通知。直链长期有效（nginx media-temp 持久化），用户亦可自行下载放入对应网盘目录。

### 微信推送（验收⑦，09:50 新鲜重试）
- `hermes send --to weixin:o9cq804F… --file scratch/gushi_t10_wechat.txt --json` → 仍 `iLink sendmessage session not ready: ret=-2 prepare failed`。
- 平台约束：需用户先给 bot 发一条消息（或重新配对）发送会话才就绪，无 agent 侧修复手段。短消息已备好，配对后重发同一文件即可。本总结改经 CLI 直接交付用户（含网盘分享 + 4 条直链）。

### 卡状态更新（本收口执行）
- T5c t_6a7717be → done：seg-01-v2 生产+断言全 PASS；审核微信 12-24 19:22 已发；网盘小文件已入库；成片=直链交付+cron 自动补归档；两处逻辑修复效果待用户审看确认（遗留，不阻塞）。
- T6 t_1db6a15c → done：seg-02 同口径收口（生产侧全 PASS，直链+cron）。
- T7 t_73477064 → done：seg-03 同口径收口（生产侧全 PASS，直链+cron）。
- T10 t_6eb0bf45 → done：实质收口已 commit a403de4（已 push）；本节补新鲜核验+用户确认口径+卡状态终态；⑦微信推送属外部阻断，如实记遗留，不再阻塞卡。

### 遗留事项（终版）
1. 4 段成片 mp4 待入网盘：cron 自动重试（至 ≈12-26 01:25），或用户下载直链放入 /wuhoo-assets/视频/gushi-chuanyue-20261224/seg-XX/ 对应目录。
2. 微信通道待重新配对：用户给 bot 发任意消息后重发 scratch/gushi_t10_wechat.txt（cron 补归档完成通知亦依赖此通道）。
3. 最终人工审核：用户审看 5 段（seg-01 以精修 v2 为准），焦点见五节。
4. 冗余布点清理（seg-05 旧布点 2441ea8b/6342dfbb 等）待用户确认；4 条交付直链布点 + seg-04 双布点保留勿删。

### git
- 本节 commit + push origin hermes-agent（仅文本，照片/成片不进 git）；hash 见 git log（两段式避免自指）。