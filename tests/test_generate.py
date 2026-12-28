import datetime, sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import generate as g
class T(unittest.TestCase):
    def test_daily_deterministic(self):
        ps=[{"name":str(i)} for i in range(10)]
        d=datetime.date(2026,12,27)
        self.assertEqual(g.daily_pick(ps,d), g.daily_pick(ps,d))
        self.assertNotEqual(g.daily_pick(ps,d), g.daily_pick(ps,d+datetime.timedelta(days=1)))
    def test_daily_empty(self): self.assertEqual(g.daily_pick([]), [])
    def test_render_escapes(self):
        p=[{"name":"<x>","url":"https://e.com","desc":"<script>","stars":1,"lang":"Go","topic":"llm","pushed":""}]
        h=g.render(p,"t","s"); self.assertIn("&lt;script&gt;",h); self.assertIn("今日精选",h)
if __name__=="__main__": unittest.main()
class T2(unittest.TestCase):
    def test_recent_sorted(self):
        ps=[{"name":"a","pushed":"2026-01-01"},{"name":"b","pushed":"2026-12-01"},{"name":"c","pushed":""}]
        self.assertEqual([p["name"] for p in g.recent_updates(ps)],["b","a"])
    def test_render_v2(self):
        p=[{"name":"x/y","url":"https://e.com","desc":"d","stars":1,"lang":"Go","topic":"llm","pushed":"2026-12-27"}]
        h=g.render(p,"t","s")
        for s in ["更新看板","学习路线清单","localStorage","gh-roadmap-v2","2026-12-27"]:
            self.assertIn(s,h)

class T3(unittest.TestCase):
    def test_weekly_deterministic_and_rotates(self):
        d=datetime.date(2026,12,29)
        self.assertEqual(g.weekly_pick(d), g.weekly_pick(d))
        self.assertNotEqual(g.weekly_pick(d), g.weekly_pick(d+datetime.timedelta(weeks=1)))
        self.assertEqual(len(g.weekly_pick(d)), 2)
    def test_render_weekly(self):
        p=[{"name":"x/y","url":"https://e.com","desc":"d","stars":1,"lang":"Go","topic":"llm","pushed":""}]
        h=g.render(p,"t","s"); self.assertIn("本周知识卡片",h); self.assertIn("本周练习",h)
