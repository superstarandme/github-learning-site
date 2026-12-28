#!/usr/bin/env python3
"""Generate GitHub learning showcase static site. Stdlib only."""
import json, os, sys, urllib.request, urllib.parse, datetime, html
ROOT = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com"; API = "https://api.github.com"
TOPICS = [("ros2","ROS 2 机器人"),("robotics","机器人"),("llm","大模型"),
          ("machine-learning","机器学习"),("computer-vision","计算机视觉")]
SEED = [
 {"name":"ros2/ros2","url":GH+"/ros2/ros2","desc":"ROS 2 官方主仓库","stars":0,"lang":"C++","topic":"ros2","pushed":""},
 {"name":"ros-navigation/navigation2","url":GH+"/ros-navigation/navigation2","desc":"ROS 2 导航框架 Nav2","stars":0,"lang":"C++","topic":"ros2","pushed":""},
 {"name":"ollama/ollama","url":GH+"/ollama/ollama","desc":"本地运行大模型","stars":0,"lang":"Go","topic":"llm","pushed":""}]
def fetch_topic(topic, per_page=6):
    q = urllib.parse.quote(f"topic:{topic} stars:>500")
    url = f"{API}/search/repositories?q={q}&sort=stars&order=desc&per_page={per_page}"
    req = urllib.request.Request(url, headers={"User-Agent":"github-learning-site","Accept":"application/vnd.github+json"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.load(r)
    return [{"name":it["full_name"],"url":it["html_url"],"desc":(it.get("description") or "")[:160],
             "stars":it.get("stargazers_count",0),"lang":it.get("language") or "-",
             "topic":topic,"pushed":(it.get("pushed_at") or "")[:10]} for it in data.get("items",[])]
def collect():
    projects, errors = [], []
    for topic,_ in TOPICS:
        try: projects += fetch_topic(topic)
        except Exception as e: errors.append(f"{topic}: {type(e).__name__}")
    seen, uniq = set(), []
    for p in projects:
        if p["name"] not in seen: seen.add(p["name"]); uniq.append(p)
    return uniq, errors
def load_last_good():
    try:
        with open(os.path.join(ROOT,"data","projects.json"),encoding="utf-8") as f:
            return json.load(f).get("projects",[])
    except Exception: return []
def daily_pick(projects, date=None, n=3):
    if not projects: return []
    date = date or datetime.date.today()
    s = date.toordinal() % len(projects)
    return [projects[(s+i)%len(projects)] for i in range(min(n,len(projects)))]
ROADMAP = [("git-basics","Git 基础：clone / commit / push / pull"),
 ("github-flow","GitHub 协作：Issue / PR / 分支"),
 ("read-readme","读懂一个优秀项目 README 与目录结构"),
 ("ros2-basics","ROS 2 基础：节点 / 话题 / 服务"),
 ("ros2-nav","ROS 2 导航 Nav2 入门"),
 ("llm-local","本地大模型：Ollama 跑通第一个模型"),
 ("ml-basics","机器学习基础：训练 / 评估 / 过拟合"),
 ("cv-basics","计算机视觉：OpenCV 图像处理入门"),
 ("first-pr","给开源项目提第一个 PR"),
 ("own-project","发布自己的第一个开源项目")]
WEEKLY_CARDS = [
 ("ros2-node-topic","ROS 2 节点与话题","节点是干活的进程，话题是广播频道：发布者喊、订阅者听，互不知道对方是谁。先跑通 talker/listener，再谈服务与动作。","闭卷写出：节点、话题、发布、订阅各一句话，并默写 ros2 topic list / echo 命令。"),
 ("retrieval-practice","提取练习","看懂不等于学会：合上资料主动回忆，才是把知识钉进长期记忆的动作。错题比对题更有信息量。","对本周学的一个概念，闭卷写 5 道自测题并作答，错的排进间隔复习。"),
 ("git-small-commits","小步提交","一次提交只做一件事，信息写清为什么。出了问题能精准回退，评审的人也看得懂。","把手头改动拆成不超过 3 个逻辑提交，每个提交信息一句话说清目的。"),
 ("read-readme","读 README 的顺序","先看它解决什么问题、快速开始、目录结构，最后才看实现。15 分钟判断一个项目值不值得深入。","挑站内一个项目，15 分钟写下：解决什么、怎么跑、目录分工、一个疑问。"),
 ("spaced-review","间隔复习","遗忘是指数衰减的：在快忘时复习（2/7/30 天），比一次学透更省总时间。","把本周错题按 2/7/30 天排期，写进清单并勾掉已到期的。"),
 ("debug-hypothesis","调试先假设","报错先读最后一行，提出一个假设，用最小检查验证，一次只改一处。乱改五处等于没改。","下次报错时先写：症状→假设→最小检查→结果，再动手改代码。"),
 ("profile-context","个人档案跨 AI","把目标、打法、红线写成一份脱敏档案，换任何 AI 粘贴即接上；隐私与密钥绝不入档。","检查你的 AI 上下文版档案：目标/偏好/红线齐全，且无任何隐私字段。"),
 ("evidence-first","证据优先","结论要带证据：跑了什么、数字多少、什么失败、什么未验证。没验证就明说未验证。","给最近一个结论补三行：证据、数字、未验证项。"),
]
def weekly_pick(date=None, n=2):
    date = date or datetime.date.today()
    y, w, _ = date.isocalendar()
    s = (y * 53 + w) % len(WEEKLY_CARDS)
    return [WEEKLY_CARDS[(s+i) % len(WEEKLY_CARDS)] for i in range(min(n, len(WEEKLY_CARDS)))]
def recent_updates(projects, n=5):
    return sorted([p for p in projects if p.get("pushed")],
                  key=lambda p: p["pushed"], reverse=True)[:n]
def render(projects, generated_at, source):
    labels = dict(TOPICS)
    def card(p):
        return (f'<article class="card" data-topic="{html.escape(p["topic"])}">'
          f'<h3><a href="{html.escape(p["url"])}" target="_blank" rel="noopener">{html.escape(p["name"])}</a></h3>'
          f'<p>{html.escape(p["desc"] or "（无简介）")}</p>'
          f'<footer>★ {p["stars"]:,} · {html.escape(p["lang"])} · {labels.get(p["topic"],p["topic"])}'
          + (f' · 更新 {html.escape(p["pushed"])}' if p["pushed"] else "") + "</footer></article>")
    filters = "".join(f'<button data-f="{t}">{l}</button>' for t,l in TOPICS)
    recent = recent_updates(projects)
    board = "".join(f'<li>{html.escape(p["pushed"])} · <a href="{html.escape(p["url"])}" target="_blank" rel="noopener">{html.escape(p["name"])}</a>（★ {p["stars"]:,}）</li>' for p in recent) or "<li>暂无更新数据</li>"
    roadmap = "".join(f'<li><label><input type="checkbox" class="road" data-k="{k}"> {html.escape(t)}</label></li>' for k,t in ROADMAP)
    return f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>GitHub 学习展示 · 每日优秀项目</title>
<style>body{{font-family:system-ui,sans-serif;max-width:960px;margin:auto;padding:16px;background:#0d1117;color:#e6edf3}}
a{{color:#58a6ff}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:12px}}
.card{{border:1px solid #30363d;border-radius:10px;padding:14px;background:#161b22}}footer{{color:#8b949e;font-size:13px}}
button,input{{margin:4px;padding:6px 12px;border-radius:16px;border:1px solid #30363d;background:#21262d;color:#e6edf3}}</style></head>
<body><h1>GitHub 学习展示</h1><p>每天看别人优秀项目，自动更新 · 数据生成于 {html.escape(generated_at)}（{html.escape(source)}）· 共 {len(projects)} 个项目</p>
<h2>今日精选</h2><div class="grid">{''.join(card(p) for p in daily_pick(projects))}</div>
<h2>本周知识卡片</h2><div class="grid">{''.join(f'<article class="card"><h3>{html.escape(t)}</h3><p>{html.escape(b)}</p><footer>本周练习：{html.escape(x)}</footer></article>' for _,t,b,x in weekly_pick())}</div>
<h2>更新看板</h2><p>最近更新的项目（按 push 时间）：</p><ul>{board}</ul>
<h2>学习路线清单</h2><p id="road-progress"></p><ul style="list-style:none;padding:0">{roadmap}</ul>
<p><small>勾选保存在本机浏览器（localStorage），不上传。</small></p>
<h2>全部项目</h2><div><button data-f="all">全部</button>{filters}<input id="q" placeholder="搜索项目…"></div>
<div class="grid" id="all">{''.join(card(p) for p in projects)}</div>
<p><small>数据来自 GitHub 公开 API，仅展示元数据与原链接；静态快照，非实时。</small></p>
<script>let f='all';function apply(){{const q=document.getElementById('q').value.toLowerCase();
document.querySelectorAll('#all .card').forEach(c=>{{c.style.display=(f=='all'||c.dataset.topic==f)&&c.textContent.toLowerCase().includes(q)?'':'none'}})}}
document.querySelectorAll('button[data-f]').forEach(b=>b.onclick=()=>{{f=b.dataset.f;apply()}});
document.getElementById('q').oninput=apply;
const RK='gh-roadmap-v2';let done={{}};try{{done=JSON.parse(localStorage.getItem(RK)||'{{}}')}}catch(e){{}}
function road(){{const boxes=document.querySelectorAll('.road');let n=0;
boxes.forEach(b=>{{b.checked=!!done[b.dataset.k];if(b.checked)n++}});
document.getElementById('road-progress').textContent='进度 '+n+' / '+boxes.length;}}
document.querySelectorAll('.road').forEach(b=>b.onchange=()=>{{done[b.dataset.k]=b.checked;
try{{localStorage.setItem(RK,JSON.stringify(done))}}catch(e){{}}road()}});
road();</script></body></html>"""
def main():
    projects, errors = collect(); source = "GitHub API"
    if not projects: projects, source = load_last_good(), "last-good 快照"
    if not projects: projects, source = SEED, "内置种子（离线兜底）"
    gen = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    os.makedirs(os.path.join(ROOT,"data"),exist_ok=True); os.makedirs(os.path.join(ROOT,"site"),exist_ok=True)
    with open(os.path.join(ROOT,"data","projects.json"),"w",encoding="utf-8") as f:
        json.dump({"generated_at":gen,"source":source,"projects":projects},f,ensure_ascii=False,indent=1)
    with open(os.path.join(ROOT,"site","index.html"),"w",encoding="utf-8") as f:
        f.write(render(projects,gen,source))
    print(json.dumps({"projects":len(projects),"source":source,"errors":errors,
                      "daily":[p["name"] for p in daily_pick(projects)]},ensure_ascii=False))
    return 0
if __name__ == "__main__": sys.exit(main())
