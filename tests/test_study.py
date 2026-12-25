import unittest
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
from study import read, ROOT


class Study(unittest.TestCase):
    def test_data(self):
        d = read("scored")
        self.assertEqual(len(d), 12960)
        self.assertTrue((d.groupby("student").size() == 72).all())
        self.assertTrue(((d.answer == d.expected) == d.correct).all())
        m = d[d.matched == 1]
        self.assertEqual(
            m.repeated.sum(), len(m) - len(m.drop_duplicates(["student", "topic"]))
        )
        self.assertEqual(read("comparison").students.sum(), 180)

    def test_ui(self):
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
        self.assertFalse(app.exception)
        app.sidebar.radio[0].set_value("Learning overview").run()
        self.assertEqual(len(app.metric), 7)
        app.selectbox[0].select("Guided").run()
        self.assertFalse(app.exception)

    def test_practice(self):
        from tutor import problem

        with patch("sarvam_client.get_api_key", return_value="mock"), patch(
            "sarvam_client.chat_completion", side_effect=[PermissionError(), "Hint"]
        ) as api:
            app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
            app.sidebar.radio[0].set_value("Practice lab").run()

            def click(label):
                next(b for b in app.button if b.label == label).click().run()
                self.assertFalse(app.exception)

            click("Ask Sarvam for a hint")
            self.assertIn("Access denied", app.warning[0].value)
            click("Ask Sarvam for a hint")
            self.assertEqual(api.call_count, 2)
            for expected in [2, 3]:
                t = app.session_state["task"]
                for _, answer, _ in problem(2, t["x"], t["b"])[1]:
                    app.text_input[0].set_value(str(answer))
                    click("Check step")
                click("Next problem")
                self.assertEqual(app.session_state["task"]["level"], expected)
            for _ in range(2):
                app.text_input[0].set_value("0")
                click("Check step")
            click("Work through this step")
            self.assertEqual(app.session_state["task"]["i"], 1)

    def test_questions(self):
        from tutor import problem

        for x in range(14, 33):
            for b in range(2, 9):
                for level, result in enumerate(
                    [x, x, x, (10 * b + 25) * 2 * b, 84 * x, x * (2 * x + b)]
                ):
                    self.assertEqual(problem(level, x, b)[1][-1][1], result)
