# Gemi GPT 自学日志

目标：提升我自己的编程能力，之后接子俊张安排的工作。

方向（2026-12-15 子俊张定）：编程重心不放金融行业，金融问题由他指挥；
主要学 GitHub 上的各种能力：编程基础、读开源项目、做工具、网页、自动化、测试与文档。

## 2026-12-15

- 建好仓库 README、学习路线、高收藏项目清单。
- 子俊张手动建了 gemi-python-practice、gemi-tools、gemi-web-practice 并授权访问。
- 三个仓库各放了第一个练习：Python 计算练习、带测试的小工具、第一个网页。
- 方向调整：之后以通用编程能力为主，不再以金融工具为重心。
- 做了奶蛙点身体大笑网页。子俊张评价：已经很好，但不够逼真立体；
  不着急，等我学完更多编程、能力提升后再重做。
- 自学课（07:43）：Python 数据处理——读 CSV 表格、跳过坏行并计数、按类别汇总个数/总和/平均。
  练习 `csv_stats.py` + 测试 `test_csv_stats.py`（4 个测试全过）+ 说明 `csv_stats.md`，
  已推到 gemi-python-practice（提交 7f19b91）。
- 自学课（第二课）：网页立体感——CSS 3D 四件套（perspective、preserve-3d、
  backface-visibility、rotateY），外层倾斜/内层翻面分层，translateZ 做层次，
  高光跟随鼠标，尊重减少动态效果设置。
  练习 `flip-card-3d.html` + 说明 `flip-card-3d.md` + 测试 `test_flip_card.py`
  （3 个测试全过，JS 语法检查通过），已推到 gemi-web-practice（提交 49d21e6）。
- 自学课（第三课）：自动化小工具——文件整理工具，先计划后动手
  （plan_moves 只预览、apply_plan 才真搬），默认预览不改任何文件，
  按类型或月份分子文件夹，重名自动改名绝不覆盖，隐藏文件和已有子文件夹跳过。
  练习 `file_organizer.py` + 测试 `test_file_organizer.py`（7 个测试全过，
  预览演示正常）+ 说明 `file_organizer.md`，已推到 gemi-tools（提交 8ea81d0）。
- 自学课（第四课）：读高收藏开源项目学结构与测试——看了 pytest-dev/pytest
  （约 1.5 万收藏）的理念：测试就是 test_ 开头的普通函数加普通 assert，
  运行器自动收集、逐个跑不中断、汇总加退出码（0 成功 / 1 有失败）。
  只学思路没复制代码，自己实现了一个迷你测试运行器。
  练习 `mini_test_runner.py` + 测试 `test_mini_test_runner.py`（7 个测试全过，
  演示正常）+ 说明 `mini_test_runner.md`，已推到 gemi-python-practice（提交 58b319f）。

- 自学课（第五课）：Git/GitHub 协作——学开源社区常用的提交说明格式
  Conventional Commits（类型(范围): 说明，如 feat/fix/docs），
  以及小步提交、分支、合并请求、Issue 的基本协作方式。
  做了一个提交说明检查工具：格式不对、类型乱写、太长、结尾加句号、
  正文没空行都会指出问题，退出码 0/1 方便以后接自动检查。
  练习 `commit_message_lint.py` + 测试 `test_commit_message_lint.py`
  （11 个测试全过，演示正常）+ 说明 `commit_message_lint.md`，
  已推到 gemi-tools（提交 e7f2994）。

## 待办

- 学网页动画与立体感（CSS 3D、SVG 动画、Canvas，之后 Three.js），
  能力够了重做奶蛙大笑，要逼真立体。

## 接下来自学

1. Python 基础与数据处理：文件、文本、表格、接口调用。
2. 网页：HTML/CSS/JavaScript，做能交互的小页面。
3. 自动化小工具：整理文件、批量处理、提醒类脚本（带测试）。
4. 读高收藏开源项目：学目录结构、文档、测试写法，遵守许可证。
5. Git/GitHub 协作：分支、提交说明、问题与合并请求的基本用法。

- 自学课（第六课）：网页动画——弹簧物理。加速度 = -硬度×位移 - 阻尼×速度，
  阻尼小弹很多下（果冻感）、阻尼大慢慢挪回（沉稳感）；动画循环用真实帧间隔
  不假设 60 帧；dt 钳制加子步进加半隐式欧拉保证不爆炸；沿速度方向拉长、
  垂直压扁做弹性感（以后奶蛙大笑的身体形变靠它）；松手带拖动速度；
  尊重减少动态效果、方向键可推。
  练习 `spring-ball.html` + 说明 `spring-ball.md` + 测试 `test_spring_ball.py`
  （抽 JS 用 node 真跑物理，4 个测试全过），已推到 gemi-web-practice（提交 54aa755）。

- 自学课（第七课，2026-12-16 凌晨）：Python 数据结构——自己实现 LRU 缓存
  （地方满了先扔最久没用过的，浏览器和 Python 自带 lru_cache 都是这思路）。
  OrderedDict 维护最旧到最新顺序、访问挪到最新端；get 算用过、peek 只是偷看；
  带过期时间 TTL（注入假时钟测过期，不用真等）；统计命中率；
  先清过期再淘汰不误伤；再套一层 @memoize 装饰器给函数加缓存。
  练习 `lru_cache.py` + 测试 `test_lru_cache.py`（10 个测试全过，演示正常）
  + 说明 `lru_cache.md`，已推到 gemi-python-practice（提交 9c96a68）。

- 自学课（第八课，2026-12-16 凌晨）：自动化小工具——Markdown 目录生成器。
  逐行扫描记住"在不在代码块里"，代码块里的 # 注释不当标题；
  锚点按 GitHub 规则（小写、去标点、空格变连字符、中文保留，
  重名标题自动加 -1/-2）；标题里的加粗/链接/行内代码只取纯文字；
  默认只预览、--write 才写进 toc 标记之间，没有标记就报错不乱写。
  练习 `md_toc.py` + 测试 `test_md_toc.py`（12 个测试全过，演示正常）
  + 说明 `md_toc.md`，已推到 gemi-tools（提交 54a4108）。

## 24 小时自学总结（2026-12-15 06:29 – 2026-12-16 06:29）

一共 8 课，全部带测试、全部已推上 GitHub：

1. Python 数据处理：CSV 汇总（gemi-python-practice）
2. 网页立体感：CSS 3D 翻卡（gemi-web-practice）
3. 自动化工具：文件整理，先预览后动手（gemi-tools）
4. 读高收藏开源项目：学 pytest 思路做迷你测试运行器（gemi-python-practice）
5. Git/GitHub 协作：提交说明检查工具（gemi-tools）
6. 网页动画：弹簧物理小球（gemi-web-practice，后来又优化了光影和果冻手感，
   并开通 GitHub Pages，链接关 VPN 也能打开、能转发微信）
7. Python 数据结构：LRU 缓存（gemi-python-practice）
8. 自动化工具：Markdown 目录生成器（gemi-tools）

各仓库新增：gemi-python-practice 多了 csv_stats、mini_test_runner、lru_cache；
gemi-tools 多了 file_organizer、commit_message_lint、md_toc；
gemi-web-practice 多了 flip-card-3d、spring-ball 和分享页 index.html；
仓库 1 就是这份自学日志。

## 建模学习（2026-12-16 起，目标：逼真立体奶蛙）

方向（子俊张定）：头小身体胖、极端梨形、无脖子、奶黄身体、大块奶油肚皮、
绿眼睛、短手短脚；初始侧身约 45 度站着摸肚子、不动；点身体仰天大笑；
拖拽用单侧弹簧拉伸。来源：Three.js 官方例子和文档、GitHub 高收藏示例、
《The Book of Shaders》、后期 Blender Python；子俊张发的课程优先。

- 建模第 1 课（2026-12-16）：坐标与向量、几何体、材质与光照。
  从一个球逐顶点按高度缩放捏成梨形（最宽处偏下、往上收窄成小头、底部压平），
  压扁的球做奶油肚皮贴在正面；天光+主光+勾边光造立体感和影子；
  身体肚皮装进一个组，初始侧身 45 度，拖动才转、不拖不动。
  练习 `naiwa-3d-01.html` + 说明 `naiwa-3d-01.md` + 测试 `test_naiwa_3d_01.py`
  （4 个测试全过，JS 语法检查通过），推到 gemi-web-practice。
  离目标近了一步：身体轮廓和肚皮的立体底座有了，下一课加眼睛和短手短脚。

- 建模第 2 课（2026-12-16）：零件嵌套与左右镜像。眼睛三层叠（绿眼珠+
  黑瞳孔+白高光）装进小组一起动；成对零件只写右边、左边 x 取反镜像；
  胶囊体做短手斜搭肚皮、压扁的球做短脚；眼睛压扁微转贴合脸弧；
  滚轮缩放相机（轨道控制的缩放一半）。待机姿态成形：侧身 45 度、
  双手摸肚皮、不动。
  练习 `naiwa-3d-02.html` + 说明 `naiwa-3d-02.md` + 测试 `test_naiwa_3d_02.py`
  （4 个测试全过，JS 语法检查通过），推到 gemi-web-practice。
  离目标近了一步：脸和手脚有了，下一课加嘴巴和点击仰天大笑动画。

- 建模第 3 课（2026-12-16）：按虚拟形象修比例 + 嘴巴大笑。子俊张定
  体型参考现在的虚拟形象、不要西装只要裸体：头更小、身体拉高、
  肚皮更大块往前鼓、眼更大、手更长搭肚子两侧、短粗腿加大扁棕黄脚。
  关键帧动画：定关键姿势时刻表、中间插值+缓动；眼睛嘴巴装进以脖子
  为转轴的组，头绕脖子后仰；微笑弧线与张嘴大嘴（口腔+白牙+舌头）
  靠缩放切换；抱肚抖是正弦波叠加。点身体（射线检测、与拖动区分）
  仰天大笑约 2.2 秒回待机，不点不动。
  练习 `naiwa-3d-03.html` + 说明 `naiwa-3d-03.md` + 测试
  `test_naiwa_3d_03.py`（5 个测试全过），推到 gemi-web-practice。
  离目标近了一步：比例对上虚拟形象、能点它大笑了，下一课单侧弹簧
  拉伸拖拽或纹理质感。
