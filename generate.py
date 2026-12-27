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
def render(projects, generated_at, source):
    labels = dict(TOPICS)
    def card(p):
        return (f'<article class="card" data-topic="{html.escape(p["topic"])}">'
          f'<h3><a href="{html.escape(p["url"])}" target="_blank" rel="noopener">{html.escape(p["name"])}</a></h3>'
          f'<p>{html.escape(p["desc"] or "（无简介）")}</p>'
          f'<footer>★ {p["stars"]:,} · {html.escape(p["lang"])} · {labels.get(p["topic"],p["topic"])}'
          + (f' · 更新 {html.escape(p["pushed"])}' if p["pushed"] else "") + "</footer></article>")
    filters = "".join(f'<button data-f="{t}">{l}</button>' for t,l in TOPICS)
    return f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>GitHub 学习展示 · 每日优秀项目</title>
<style>body{{font-family:system-ui,sans-serif;max-width:960px;margin:auto;padding:16px;background:#0d1117;color:#e6edf3}}
a{{color:#58a6ff}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:12px}}
.card{{border:1px solid #30363d;border-radius:10px;padding:14px;background:#161b22}}footer{{color:#8b949e;font-size:13px}}
button,input{{margin:4px;padding:6px 12px;border-radius:16px;border:1px solid #30363d;background:#21262d;color:#e6edf3}}</style></head>
<body><h1>GitHub 学习展示</h1><p>每天看别人优秀项目，自动更新 · 数据生成于 {html.escape(generated_at)}（{html.escape(source)}）· 共 {len(projects)} 个项目</p>
<h2>今日精选</h2><div class="grid">{''.join(card(p) for p in daily_pick(projects))}</div>
<h2>全部项目</h2><div><button data-f="all">全部</button>{filters}<input id="q" placeholder="搜索项目…"></div>
<div class="grid" id="all">{''.join(card(p) for p in projects)}</div>
<p><small>数据来自 GitHub 公开 API，仅展示元数据与原链接；静态快照，非实时。</small></p>
<script>let f='all';function apply(){{const q=document.getElementById('q').value.toLowerCase();
document.querySelectorAll('#all .card').forEach(c=>{{c.style.display=(f=='all'||c.dataset.topic==f)&&c.textContent.toLowerCase().includes(q)?'':'none'}})}}
document.querySelectorAll('button[data-f]').forEach(b=>b.onclick=()=>{{f=b.dataset.f;apply()}});
document.getElementById('q').oninput=apply;</script></body></html>"""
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
