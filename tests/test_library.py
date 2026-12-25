import unittest
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
from library_rag import Library, extract, notes, cards, messages
from pathlib import Path


class Retrieval(unittest.TestCase):
    def test_notes(self):
        lib = Library(notes())
        for i, card in enumerate(cards):
            self.assertEqual(lib.find(card[1])[0], lib.rows[i])
        self.assertFalse(lib.find("unrelatedwordxyz"))

    def test_pages(self):
        data = Path(__file__).with_name("sample.pdf").read_bytes()
        hits = Library(extract(data, "Book 1")).find("hypotenuse")
        self.assertEqual(hits[0][0], "Book 1 · PDF p. 2")
        self.assertIn("hypotenuse", messages("why", hits, "Hindi")[1]["content"])

    def test_ui(self):
        with patch("sarvam_client.get_api_key", return_value="mock"), patch(
            "sarvam_client.chat_completion", return_value="Example [1]"
        ) as api:
            app = AppTest.from_file("../app.py", default_timeout=30).run()
            app.sidebar.radio[0].set_value("Ask the textbook").run()
            app.text_input[0].set_value("map scales")
            next(b for b in app.button if b.label == "Find evidence").click().run()
            next(
                b for b in app.button if b.label == "Explain these sources"
            ).click().run()
            self.assertFalse(app.exception)
            api.assert_called_once()
            self.assertIn("kilometre", str(api.call_args))
