import unittest
from unittest.mock import patch, Mock

from bs4 import BeautifulSoup
import checker


class AuditTests(unittest.TestCase):
    def test_external_titles_are_plain_text_in_csv(self):
        import csv
        import tempfile
        from pathlib import Path
        from report import export_csv

        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder) / "report.csv"
            export_csv({"url": "https://example.test/", "score": 80,
                        "issues": [], "warnings": [], "seo": {"title": "   =1+1"}}, dest)
            with dest.open(encoding="utf-8", newline="") as stream:
                row = next(row for row in csv.reader(stream) if row[1] == "title")
            self.assertEqual(row[2], "'   =1+1")

    @patch("checker.requests.get")
    def test_error_page_cannot_pass_or_crawl(self, get):
        get.return_value = Mock(status_code=404, url="https://example.test/", content=b"missing",
                                text="missing", headers={})
        with patch.object(checker, "_check_links") as check:
            result = checker.audit_site("https://example.test/")
            self.assertEqual(result["score"], 0)
            check.assert_not_called()

    @patch("checker.requests.get")
    def test_negative_limit_never_performs_network_requests(self, get):
        with self.assertRaises(ValueError):
            checker.audit_site("https://example.test/", max_links=-1)
        get.assert_not_called()

    @patch("checker.requests.head")
    @patch("checker.requests.get")
    def test_fallback_closes_stream(self, get, head):
        head.return_value.status_code = 405
        get.return_value.status_code = 200
        result = {}
        html = BeautifulSoup('<a href="/abc">Example</a>', "html.parser")
        checker._check_links(html, "https://example.test/", result, 5, 1, "test")
        get.return_value.close.assert_called_once()
        self.assertEqual(result["links"]["broken"], 0)

    def test_decorative_images_are_not_missing_alt(self):
        result = {"warnings": [], "issues": [], "info": [], "score":100}
        checker._check_seo(BeautifulSoup('<img alt=""><img>', "html.parser"), result)
        self.assertEqual(result["seo"]["images_missing_alt"], 1)
