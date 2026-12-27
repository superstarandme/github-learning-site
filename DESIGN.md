# GitHub 学习展示网站 · 设计文档 v1

需求（用户 2026-12-27）：每天看到别人优秀项目展示、知识自动更新、自动部署、免费上线、供他人学习、不断迭代。

## 团队讨论与裁决
- 成员：Groq（gpt-oss-20b）、七牛 Conatus 出方案，智谱 GLM 盲审（双双 pass）。
- 采纳七牛为主：策展主题种子、last-good 快照容错、确定性每日轮换、只存元数据+原链接。
- 采纳 Groq：主题抓取、Actions 定时、站内搜索/标签。
- 砍掉：Hugo/Jekyll（80 行 stdlib 脚本够用，零依赖）、arXiv 论文（范围膨胀）、
  Topics RSS（未验证）、gh-pages 分支推送（改官方 deploy-pages）、评论/登录/追踪/广告。

## 功能清单（v1 已落地）
1. 今日精选：按日期确定性轮换 3 个项目，每天不同、同一天稳定。
2. 项目卡片：名称/简介/stars/语言/主题/最近更新/直达 GitHub。
3. 主题过滤：ROS 2、机器人、大模型、机器学习、计算机视觉。
4. 站内搜索：前端过滤，无后端。
5. 自动更新：GitHub Actions 每天 08:30（北京时间）抓公开 API 重新生成并部署。
6. 容错：抓取失败用 last-good 快照，再失败用内置种子，站点永不空。
7. 透明：页面标注数据生成时间与来源，静态快照非实时。

## 架构
- `generate.py`（Python 标准库，零依赖）：抓 search API（topic + stars>500）→ 去重 → 写 `data/projects.json` + `site/index.html`。
- `.github/workflows/daily.yml`：cron + 手动 + push 触发；生成→测试→提交快照→deploy-pages。
- 托管：GitHub Pages 免费（公开仓），不绑卡；自定义域名可选付费，默认不用。

## 不做清单
后端/数据库/登录/评论/用户上传/追踪广告/抓 README 全文/任意站点爬取/付费服务。

## 迭代路线
- v1（本次）：骨架+真实数据+每日自动更新方案，本地验证，等用户验收后上线。
- v2：学习路线清单（localStorage 勾选）、更新看板（近期 push 排序）、策展种子文件。
- v3：每周知识卡片（团队成员生成、Muse 核对后入库）、项目难度标注。
- 持续：每周看 Actions 成功率与数据新鲜度，失败修根因；主题按用户学习阶段调整。

## 上线步骤（用户验收后）
1. 建公开仓并推本目录；2. Settings→Pages→Source 选 GitHub Actions；
3. 手动跑一次 workflow 验证；4. 打开 Pages 地址验收。

## 发布记录
- 2026-12-27 用户批准发布。Muse 经 GitHub connector 建仓被拒（403 Resource not accessible by integration）：App 无建仓权限/新仓未勾选。待用户建公开仓 github-learning-site 并在 GitHub App 勾选后，Muse 推文件、启用 Pages、回读验证。迭代路线见上，发布后持续执行。
- 2026-12-27 主体已推 main（ae3e821）；workflow 因 GitHub App 无 workflows 权限被拒，改走替代上线：`docs/index.html`（site/index.html 副本）推仓，Pages 从 main /docs 部署。每日自动更新改由 Muse 定时任务抓取生成后推送 docs/index.html 实现，不依赖 Actions。
