"""运行 python -B tools/test_flow.py。全部模拟数据位于系统临时目录，不引入排版工具。"""
from pathlib import Path
import importlib.util
import sys
import tempfile
import unittest


def load_coordinator(directory):
    source = Path(__file__).resolve().parents[1] / "flow.py"
    spec = importlib.util.spec_from_file_location("_isolated_coordinator", source)
    instance = importlib.util.module_from_spec(spec)
    prior = sys.dont_write_bytecode
    try:
        sys.dont_write_bytecode = True
        spec.loader.exec_module(instance)
    finally:
        sys.dont_write_bytecode = prior
    instance.BASE = directory
    return instance


class FlowTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="gcg-test-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.f = load_coordinator(self.root)
        self.step("A")

    def step(self, expected, rejected=()):
        self.assertEqual(self.f.BASE, self.root)
        self.state, errors = self.f.sync()
        self.assertEqual(set(errors), set(rejected), errors)
        self.assertEqual(self.state["stage"], expected)
        self.assertFalse(any(self.root.rglob("*.pdf")))
        if expected != "P":
            # build 和 publish 的首个入口均为 gate，测试不触发渲染。
            with self.assertRaises(ValueError):
                self.f.gate(self.state)

    def submit(self, who, content, *, end=True):
        inbox = self.f.inbox(who, self.state["stage"])
        self.assertEqual(inbox.resolve().relative_to(self.root).parts[0], "work")
        self.f.put(inbox, content + ("\n" + self.f.END if end else ""))

    def cards(self, who, count):
        body = "\n".join("- " + k + "：TEST 1–3" for k in ("区间", "形变", "降阻", "现实", "反证"))
        prefix = self.f.PREFIX[who]
        return "\n".join(f"## {prefix}{n:02} TEST\n{body} 0\n- 来源：https://test.invalid/{n}"
                         for n in range(1, count+1))

    def answer(self, who, overrides=None):
        rows = []
        for key, (owner, _) in self.f.proposals().items():
            if owner != who:
                nums = (overrides or {}).get(key, [10, 10, 10, 10, 5, 5])
                rows.append("|" + key + "|" + "|".join(map(str, nums)) + "|TEST-ONLY-000000|")
        return "\n".join(rows)

    def first(self):
        for who, count in zip(self.f.ROLES, (7, 8, 10)):
            self.submit(who, self.cards(who, count))
        self.step("B")

    def prepare(self):
        self.first()
        for who in self.f.ROLES:
            self.submit(who, self.answer(who))
        self.step("C")
        self.assertEqual(self.state["five"], ["C01", "C02", "C03", "C04", "C05"])
        parts = [f"## {key} TEST\n机理 估算 实验 风险 判定 来源" for key in self.state["five"]]
        for who in self.f.ROLES:
            self.submit(who, "\n".join(parts))
        self.step("D1")

    def blank(self, n):
        return f"# TEST-{n}\nJamesGCG\n理论 工具 测量 数据处理 参考文献\n" + " ".join(self.state["five"])

    def version(self, n):
        self.submit("GPT", self.blank(n))
        self.step(f"V{n}")
        return self.f.h(self.f.draft(n))

    def vote(self, who, digest, passed):
        result = "通过" if passed else "需修改"
        issue = "无" if passed else "TEST"
        self.submit(who, f"版本：{digest}\n判定：{result}\n理论 工具 测量 数据处理\n明显错误：{issue}")

    def decide(self, digest, action, issue="无"):
        self.submit("GPT", f"版本：{digest}\nClaude TEST\nGemini TEST\n决定：{action}\n明显错误：{issue}")

    def test_bounds_and_incomplete_inbox(self):
        self.submit("GPT", self.cards("GPT", 6))
        self.submit("Gemini", self.cards("Gemini", 11))
        self.submit("Claude", self.cards("Claude", 7), end=False)
        self.step("A", ("GPT", "Gemini"))
        self.assertFalse(self.state["locked"])
        self.submit("GPT", self.cards("GPT", 7).replace("区间：TEST 1–3","区间："))
        self.step("A", ("GPT", "Gemini"))
        self.first()
        self.assertEqual(len(self.f.proposals()), 25)

    def test_complete_peer_scores_and_tie_breaks(self):
        self.first()
        valid = self.answer("GPT")
        lines = valid.splitlines()
        self.assertEqual(len(lines), 18)
        for wrong in (valid + "\n" + lines[0].replace("C01", "P01"),
                      valid + "\n" + lines[0], "\n".join(lines[1:]),
                      valid.replace("|10|", "|26|", 1)):
            self.submit("GPT", wrong)
            self.step("B", ("GPT",))
        # 总分相同，依次检验前三项的优先级以及最后的编号顺序。
        adjusted = {"P02":[11, 9, 10, 10, 5, 5], "P01":[10, 11, 9, 10, 5, 5],
                    "G01":[10, 10, 11, 9, 5, 5]}
        for who in ("GPT", "Claude"):
            self.submit(who, self.answer(who, adjusted))
        self.step("B")
        self.assertNotIn("five", self.state)
        self.submit("Gemini", self.answer("Gemini", adjusted))
        self.step("C")
        self.assertEqual(self.state["five"], ["P02", "P01", "G01", "C01", "C02"])

    def test_second_round_requires_new_text_and_two_fresh_reviews(self):
        self.prepare()
        first = self.version(1)
        self.submit("Claude", f"版本：{first}\n判定：通过\n理论 工具 测量 数据处理\n明显错误：TEST")
        self.step("V1", ("Claude",))
        self.vote("Claude", first, True)
        self.vote("Gemini", first, False)
        self.step("X1")
        self.decide(first, "定稿")
        self.step("X1", ("GPT",))
        self.decide(first, "修订", "TEST")
        self.step("D2")
        self.submit("GPT", self.blank(1))
        self.step("D2", ("GPT",))
        second = self.version(2)
        self.vote("Claude", first, True)
        self.vote("Gemini", second, True)
        self.step("V2", ("Claude",))
        self.vote("Claude", second, True)
        self.step("X2")
        self.decide(first, "定稿")
        self.step("X2", ("GPT",))
        self.decide(second, "定稿", "TEST")
        self.step("X2", ("GPT",))
        self.decide(second, "定稿")
        self.step("P")
        self.assertEqual(self.f.gate(self.f.ledger()), self.f.draft(2))
        self.step("P")

    def test_third_round_must_stop_if_unresolved(self):
        self.prepare()
        for n in range(1, 4):
            digest = self.version(n)
            self.vote("Claude", digest, False)
            self.vote("Gemini", digest, True)
            self.step(f"X{n}")
            self.decide(digest, "修订", "TEST")
            if n < 3:
                self.step(f"D{n+1}")
            else:
                self.step("X3", ("GPT",))
                self.decide(digest, "受阻", "TEST")
                self.step("H")
                self.step("H")
                self.assertNotIn("final", self.state)

    def test_changed_frozen_content_is_rejected(self):
        self.first()
        target = self.f.file("A", "GPT")
        self.f.put(target, self.cards("GPT", 8))
        with self.assertRaises(ValueError):
            self.f.ledger()
        with self.assertRaises(ValueError):
            self.f.sync()


if __name__ == "__main__":
    unittest.main(verbosity=2)
