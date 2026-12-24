import unittest
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
from study import read, ROOT

class Study(unittest.TestCase):
    def test_data(self):
        d=read('scored')
        self.assertEqual(len(d),12960)
        self.assertTrue((d.groupby('student').size()==72).all())
        self.assertTrue(((d.answer==d.expected)==d.correct).all())
        m=d[d.matched==1]
        self.assertEqual(m.repeated.sum(),len(m)-len(m.drop_duplicates(['student','topic'])))
        self.assertEqual(read('comparison').students.sum(),180)

    def test_ui(self):
        app=AppTest.from_file(str(ROOT/'app.py'),default_timeout=30).run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.metric),7)
        app.selectbox[0].select('Guided').run()
        self.assertFalse(app.exception)
        with patch('sarvam_client.get_api_key',return_value='mock'),patch('sarvam_client.chat_completion',return_value='Example') as api:
            app.radio[0].set_value('Practice lab').run()
            app.number_input[0].set_value(16)
            app.number_input[1].set_value(23).run()
            self.assertTrue(app.warning)
            app.button[0].click().run()
            api.assert_called_once()
            self.assertFalse(app.exception)
