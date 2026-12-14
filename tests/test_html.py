from pathlib import Path
from html.parser import HTMLParser
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
HTML_FILE = PROJECT_ROOT / "index.html"


class WebsiteParser(HTMLParser):

    def __init__(self):
        super().__init__()
        self.title_found = False
        self.h1_found = False
        self.in_h1 = False
        self.h1_text = ""

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.title_found = True
        if tag == "h1":
            self.h1_found = True
            self.in_h1 = True

    def handle_endtag(self, tag):
        if tag == "h1":
            self.in_h1 = False

    def handle_data(self, data):
        if self.in_h1:
            self.h1_text += data.strip()


class WebsiteTests(unittest.TestCase):

    def test_html_file_exists(self):
        self.assertTrue(HTML_FILE.exists())

    def test_html_has_title_and_heading(self):
        html = HTML_FILE.read_text(encoding="utf-8")

        parser = WebsiteParser()
        parser.feed(html)

        self.assertTrue(parser.title_found)
        self.assertTrue(parser.h1_found)

    def test_welcome_message_exists(self):
        html = HTML_FILE.read_text(encoding="utf-8")

        parser = WebsiteParser()
        parser.feed(html)

        self.assertTrue(len(parser.h1_text) > 0, "<h1> heading must not be empty")


if __name__ == "__main__":
    unittest.main()