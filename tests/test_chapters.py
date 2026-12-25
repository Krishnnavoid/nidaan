import unittest
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
from chapters import *


class Chapters(unittest.TestCase):
    def test_bank(self):
        for n in range(2, 15):
            for k in range(14):
                for d in range(3):
                    q, rows = build(k, d, n)
                    self.assertEqual(len(rows), d + 1)
                    for row in rows:
                        self.assertFalse(diagnose(row, row[1]))
                        self.assertEqual(diagnose(row, row[3]), row[4], (k, n, row))

    def test_search(self):
        for i, card in enumerate(cards):
            self.assertEqual(retrieve(card[0])[0], [i])
        self.assertEqual(retrieve("hard map scales"), ([9], 2))
        self.assertEqual(retrieve("easy part 2 chapter 3"), ([9], 0))
        self.assertEqual(retrieve("chapter 3")[0], [2, 9])

    def test_coach(self):
        with patch("sarvam_client.get_api_key", return_value="mock"), patch(
            "sarvam_client.chat_completion", return_value="Hint"
        ) as api:
            app = AppTest.from_file("../app.py", default_timeout=30).run()

            def click(name):
                next(b for b in app.button if b.label == name).click().run()
                self.assertFalse(app.exception)

            app.text_input[0].set_value("hard map scales private")
            click("Find practice")
            n = app.session_state["lesson"]["n"]
            app.text_input[1].set_value(str(100000 * n))
            click("Check my answer")
            click("Explain my reasoning with Sarvam")
            self.assertIn("Convert centimetres", str(api.call_args))
            self.assertNotIn("private", str(api.call_args))
            for ans in [n, 6 * n, 30 * n]:
                app.text_input[1].set_value(str(ans))
                click("Check my answer")
            click("Another like this")
            self.assertNotEqual(app.session_state["lesson"]["n"], n)
