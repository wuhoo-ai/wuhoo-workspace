# 古诗穿越 · 三年级上册古诗背诵教育视频（5 段分镜脚本）

## 项目缘起

用户孩子读三年级，要用 AI 视频帮背古诗：小学生上课打盹，穿越回对应朝代的诗词场景，
与诗人一起朗诵、对诗，梦醒后流利背出诗句。本项目交付 5 段可直接提交 happywan 的
分镜提示词脚本。**本阶段只写脚本，不生成视频**——语文老师与小学生主角的照片尚未提供，
照片到位后才试产。

## 故事设定（固定，勿改）

每段 45 秒、6 个镜头、独立成片：

1. 现代语文课堂，老师讲课，学生打盹趴桌睡着；
2. 金光粒子 + 水墨雾从课本升起包裹学生，教室溶解，学生坠落穿越（衣着不变）；
3. 落到诗词场景，遇见诗人；
4. 诗人吟前两句，学生对后两句，两人齐诵后两句；
5. 水墨雾再起，告别回归；
6. 学生惊醒坐直，流利背出后两句，老师微笑赞许。

5 段可单独播放，也可拼接成合集。

## 人物锁定规则（铁律）

- **图1 = 语文老师**（`--ref-image` 第 1 张 `assets/teacher.jpg`）：外貌/发型/服装完全参考照片；
  只出现在镜头1与镜头6（课堂），不穿越。
- **图2 = 小学生主角**（`--ref-image` 第 2 张 `assets/student.jpg`）：外貌/发型/服装完全参考照片；
  全部镜头出现；**现代服装全程不变（含古代梦境）**——这是穿越标记，也是用户「锁定衣着」
  的字面要求，不换古装。
- **诗人无参考照片**，按各段 prompt 中的设计文本锁定（外貌/服饰形制/气质），全片稳定。
- 每段 prompt 必写一致性声明：「老师与学生是两个不同的人，不能共用同一张脸；学生与老师的
  脸色、发型、服装结构全片稳定统一，不要换脸，不要服装漂移；诗人外貌服装全片稳定。」
- 音色：老师「与图1人物性别年龄一致，温和自然」；学生「与图2孩子性别一致的童声，清亮」；
  诗人 = 成年男声，古风吟诵腔，语速舒缓。老师/学生性别以照片为准，脚本不写死男/女。

照片要求详见 `assets/README.md`（teacher.jpg / student.jpg 待用户提供，勿造占位图）。

## 风格锚（古风 + 写实）

写实电影质感：自然光、浅景深、真实皮肤与织物纹理（棉麻丝绸）、中式古典构图留白。
课堂 = 冷白日光现代场景；古代梦境 = 暖金柔光 + 轻微梦幻边缘光晕，区分两个世界。
禁 neon/发光体/体积光语义。古代场景服饰形制准确：唐 = 圆领袍 + 幞头，
宋 = 直裰/圆领 + 儒巾/东坡巾；禁清装辫子。

## 选诗表（5 首选，全部三年级上册课文古诗）

| 段号 | 诗题 | 作者 | 单元出处 | prompt 文件 |
|---|---|---|---|---|
| seg-01 | 《山行》 | 唐·杜牧 | 第二单元课文 | `segments/seg-01-shan-xing.txt` |
| seg-02 | 《望天门山》 | 唐·李白 | 第六单元课文 | `segments/seg-02-wang-tianmen-shan.txt` |
| seg-03 | 《饮湖上初晴后雨》 | 宋·苏轼 | 第六单元课文 | `segments/seg-03-yin-hu-shang-chu-qing-hou-yu.txt` |
| seg-04 | 《望洞庭》 | 唐·刘禹锡 | 第六单元课文 | `segments/seg-04-wang-dongting.txt` |
| seg-05 | 《夜书所见》 | 宋·叶绍翁 | 第二单元课文 | `segments/seg-05-ye-shu-suo-jian.txt` |

备选（仅列表，未写脚本）：

| 诗题 | 作者 | 单元出处 |
|---|---|---|
| 《早发白帝城》 | 唐·李白 | 第六单元日积月累 |
| 《所见》 | 清·袁枚 | 第一单元日积月累 |
| 《采莲曲》 | 唐·王昌龄 | 第七单元日积月累 |
| 《赠刘景文》 | 宋·苏轼 | 第二单元课文 |

注：备选《所见》为清代作品，若启用需单独拍板服饰形制（当前风格锚禁清装辫子，与清代场景冲突）。

## 易错字警示（给家长）

- 「白云**生**处有人家」——是「生处」，不是「深处」。
- 「遥望洞庭山水**翠**」——是「山水翠」，不是「山水色」。
- 「知有儿童**挑**促织」——「挑」读 **tiǎo**（捉蟋蟀），不读 tiāo。

## 参数单（不写进 prompt 正文）

| 参数 | 值 | 说明 |
|---|---|---|
| model | `happywan` | Token Plan cn-beijing，45s 多镜头，24fps；标准版可调（12-24 探针实证），happywan-prime 当前 404 |
| reference_task_type | `reference` | 照片参考锁人物模式 |
| resolution | `720P` 试产 / `1080P` 成片 | 先 720P 验证方向再上强度 |
| ratio | `16:9` | 横屏默认，可改 `9:16` 竖屏 |
| duration | `45` | happywan 上限 45s，6 镜时间戳正好覆盖 |
| audio | `true` | 原生音频（台词/BGM/音效），开关同价 |
| watermark | `false` | 无水印 |
| return_last_frame | `true`（可选） | 成功附尾帧 JPEG，供拼接/链式参考 |
| media 顺序 | `teacher.jpg` 在前、`student.jpg` 在后 | 图1=老师、图2=学生，**顺序不可反** |
| prompt | `segments/seg-0N-*.txt` 全文 | 纯文本 `$(cat)` 提交 |
| seed / prompt_extend | 不适用 | happywan 无此二参数 |

## 生产命令模板（照片到位后执行）

```bash
cd ~/wuhoo-workspace/docs/gushi-chuanyue-video

# 试产 seg-01（只提交拿 task_id，长任务纪律）
python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-video-generation/gen_video.py \
  --model happywan --prompt "$(cat segments/seg-01-shan-xing.txt)" \
  --ref-image assets/teacher.jpg --ref-image assets/student.jpg \
  --reference-task-type reference --resolution 720P --duration 45 --ratio 16:9 \
  --return-last-frame --submit-only --output out/seg-01.mp4

# 拿 task_id 后有界续查下载（task_id 与 video_url 均 24h 有效，当天下载归档）
python3.11 ~/wuhoo-workspace/skills/shared/wuhoo-video-generation/gen_video.py \
  --task-id <task_id> --output out/seg-01.mp4
```

其余 4 段替换 prompt 文件名与输出名即可（seg-02 … seg-05）。

## 预算

- 公示价参考：45s × 720P = ¥27/条（Token Plan 按 Credits 计，首发低至 5 折），5 条 ≈ ¥135；
  1080P ¥54/条，5 条 ≈ ¥270。
- 流程：**先试产 seg-01 → 用户人工审核（唯一终闸）→ 批量**。不无限重烧。

## 审核焦点（人工审核 = 唯一终闸）

- 人物一致：老师/学生是否换脸、服装漂移（学生现代服装必须全程不变）；
- 朗诵完整：是否丢句吞字（尤其镜头4三子拍与镜头6背诵）；
- 时间戳执行：6 镜切点是否按 00:00/07/11/18/34/39/45 执行（台词可能驱动段长重分配，重点听台词是否被切点截断）；
- 台词音色：老师温和自然、学生童声清亮、诗人古风吟诵腔；
- 穿越转场：金光水墨雾是否温暖柔和不恐怖，教室溶解/回归是否自然。

## 下一步

待用户照片（teacher.jpg / student.jpg）→ 试产 seg-01（720P）→ 用户人工审核 → 批量 5 段 →
网盘配对归档（wuhoo-netdisk 技能，`/wuhoo-assets/视频/gushi-chuanyue-<日期>/`，prompt.md + 成片配对）。
git 归档由 T4 卡统一 commit（本卡禁止 git 操作）。

## 设计默认（可调整，未拍板项标注）

- 学生现代服装全程不变（按「锁定衣着」字面要求，也是穿越标记）——**待用户确认**；
- 老师只出现在课堂（镜头1/6），不穿越——**待用户确认**；
- 16:9 横屏（可改 9:16 竖屏）——**待用户确认**；
- 5 段选诗为三上 5 首课文古诗，备选 4 首未写脚本——**待用户确认**。

## 目录结构

```
docs/gushi-chuanyue-video/
├── README.md                 # 本文件：项目总览 + 参数单 + 生产命令
├── storyboard.md             # 5 段 × 6 镜分镜总表
├── segments/                 # 5 段完整可提交 prompt（纯文本）
│   ├── seg-01-shan-xing.txt
│   ├── seg-02-wang-tianmen-shan.txt
│   ├── seg-03-yin-hu-shang-chu-qing-hou-yu.txt
│   ├── seg-04-wang-dongting.txt
│   └── seg-05-ye-shu-suo-jian.txt
├── assets/
│   └── README.md             # 照片放置要求（teacher.jpg/student.jpg 待提供）
└── verify.py                 # 自检脚本（唯一验收标准）
```

## 自检

```bash
python3.11 docs/gushi-chuanyue-video/verify.py          # 全量验收
python3.11 docs/gushi-chuanyue-video/verify.py --seg 1  # 单段（按段落盘时用）
```

断言：①8 文件存在；②每段 prompt 含该段诗文全文逐字 substring；③每段含「图1」「图2」绑定
与「不能共用同一张脸」「服装」一致性关键词；④每段 6 个镜头时间戳首尾相接覆盖 0–45s；
⑤5 段诗文与任务书逐字一致。