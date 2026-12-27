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
