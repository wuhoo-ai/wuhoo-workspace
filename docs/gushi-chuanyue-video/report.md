# T4 收尾报告 — 古诗穿越教育视频立项 + HappyWan 技能升级

日期：2026-12-24 ｜ 任务卡：t_87e4959d（T4，父卡 T1=t_a3c724a3 / T2=t_32d843a1 / T3=t_08dab000）
工作目录：/home/admin/wuhoo-workspace（分支 hermes-agent）

本报告即续点：每完成一步追加结果，后续运行从「归档与留档结果」节的空缺处继续。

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

## 三、归档与留档结果（逐步追加）

- git commit hash：（待填）
- git push origin hermes-agent：（待填）
- 技能同步 sync_skills.py / sync_skills_to_publish.sh：（待填）
- MemPalace drawer_id + search 回验：（待填）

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