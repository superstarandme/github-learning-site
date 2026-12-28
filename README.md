# GitHub 学习展示 · 每日优秀项目

每天打开一个页面，看别人优秀的开源项目，顺手学 GitHub。

**在线访问**：https://superstarandme.github.io/github-learning-site/

## 这是什么

一个免费、自动更新的项目展示站，面向 GitHub 初学者和想找学习素材的人：

- **今日精选**：每天轮换 3 个项目，每天打开都不一样
- **项目卡片**：名称、简介、stars、语言、主题、最近更新，点卡片直达原仓库
- **主题过滤**：ROS 2、机器人、大模型、机器学习、计算机视觉
- **站内搜索**：前端过滤，无后端、无数据库、无登录
- **每日自动更新**：定时抓取 GitHub 公开数据重新生成并部署，抓取失败自动用上次快照，站点不会空

数据来自 GitHub 公开 API，只展示项目元数据和原链接，不搬运代码。页面标注生成时间，静态快照非实时。

## 截图

> 状态：**待补真实截图（2026-12-27）**。本节只有拍摄步骤和占位说明，没有伪造或生成的图片；
> 截图补齐前不要对外宣称“有截图展示”。

需要 3 张真实截图（手机或电脑浏览器打开在线站点后截取，不修图造假、不裁掉生成时间）：

1. `assets/screenshot-home.png`：首页全貌，能看到标题、今日精选 3 个项目和生成时间；
2. `assets/screenshot-filter.png`：点一个主题（如 ROS 2）过滤后的卡片列表；
3. `assets/screenshot-mobile.png`（可选）：手机打开首页的效果，用于小红书/抖音配图。

拍摄步骤：

1. 打开 https://superstarandme.github.io/github-learning-site/ ，等页面加载完，确认生成时间是当天；
2. 电脑：浏览器窗口拉到常用宽度后系统截图；手机：直接系统截屏。截前关掉与本站无关的通知弹窗；
3. 检查画面里没有个人隐私（账号、通知、其他标签页标题等），有就重截；
4. 图片存到仓库 `assets/` 目录，文件名按上面三项，PNG 格式，单张尽量小于 1 MB；
5. 存好后删掉下面注释符号，让图片在本节显示，并回读 GitHub 仓库页确认图片能打开。

<!-- 截图存好后取消注释：
![首页截图](assets/screenshot-home.png)
![主题过滤截图](assets/screenshot-filter.png)
-->

## 本地运行

```bash
python3 generate.py          # 抓取并生成 site/index.html
python3 -m unittest discover -s tests -v
```

Python 标准库零依赖。设计与迭代路线见 [DESIGN.md](DESIGN.md)。

## 迭代路线

- v2：学习路线清单、更新看板、策展种子文件
- v3（已上线）：每周知识卡片（按 ISO 周轮换 2 张，含本周练习）；项目难度标注待做
- 持续：按学习阶段调整主题，失败修根因

## Topics 建议（仓库设置里添加，待仓库主人手动添加）

`github` `learning` `open-source` `ros2` `robotics` `machine-learning` `llm` `computer-vision` `github-pages` `daily-projects`

添加方法：仓库主页右侧 About 栏点齿轮图标 → Topics 输入框逐个输入上面 10 个标签（每个输完按回车）→ Save changes。添加后删掉本节“待手动添加”字样。

## 说明

- 托管：GitHub Pages 免费上线，不绑卡
- 本站只做展示与学习引导，项目版权归原作者，点击卡片去原仓库支持作者
- 欢迎提 Issue 推荐好项目或主题
