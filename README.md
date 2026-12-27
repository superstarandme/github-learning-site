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

> 截图待补：上线后截取首页（今日精选 + 项目卡片）和主题过滤效果，存 `docs/screenshot.png` 后在此处引用：
> `![首页截图](docs/screenshot.png)`

## 本地运行

```bash
python3 generate.py          # 抓取并生成 site/index.html
python3 -m unittest discover -s tests -v
```

Python 标准库零依赖。设计与迭代路线见 [DESIGN.md](DESIGN.md)。

## 迭代路线

- v2：学习路线清单、更新看板、策展种子文件
- v3：每周知识卡片、项目难度标注
- 持续：按学习阶段调整主题，失败修根因

## Topics 建议（仓库设置里添加）

`github` `learning` `open-source` `ros2` `robotics` `machine-learning` `llm` `computer-vision` `github-pages` `daily-projects`

## 说明

- 托管：GitHub Pages 免费上线，不绑卡
- 本站只做展示与学习引导，项目版权归原作者，点击卡片去原仓库支持作者
- 欢迎提 Issue 推荐好项目或主题
