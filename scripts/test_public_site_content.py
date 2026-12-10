"""Catch public-facing editorial notes and unfinished placeholder sections."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_TEMPLATES = [* (ROOT / "src/pages").rglob("*.astro"),
                    * (ROOT / "src/components").rglob("*.astro")]

class PublicSiteContentTests(unittest.TestCase):
    def test_no_internal_editorial_notes(self):
        forbidden = (
            "pre-launch", "link audit", "not located during",
            "citation counts are intentionally omitted",
            "coming first", "quality before frequency",
            "the site is ready for", "when the first article is prepared",
            "verified record", "specific findings will be linked here",
        )
        for path in PUBLIC_TEMPLATES:
            with self.subTest(page=str(path.relative_to(ROOT))):
                body = path.read_text(encoding="utf-8").casefold()
                for phrase in forbidden:
                    self.assertNotIn(phrase, body)

    def test_no_outdated_active_student_titles(self):
        forbidden = (
            "phd researcher", "phd student", "research scholar",
            "2023–present", "current doctoral research",
            "currently pursuing my phd",
        )
        source_dirs = (ROOT / "src/pages", ROOT / "src/components", ROOT / "src/layouts")
        for directory in source_dirs:
            for path in directory.rglob("*.astro"):
                with self.subTest(page=str(path.relative_to(ROOT))):
                    body = path.read_text(encoding="utf-8").casefold()
                    for phrase in forbidden:
                        self.assertNotIn(phrase, body)

    def test_reading_page_has_real_publication_links(self):
        body = (ROOT / "src/pages/posts/index.astro").read_text(encoding="utf-8")
        self.assertIn("10.1016/j.crm.2026.100919", body)
        self.assertIn("10.1007/s41685-026-00441-w", body)
        self.assertIn('href="/publications/"', body)

    def test_awards_have_no_explanatory_verification_note(self):
        body = (ROOT / "src/pages/awards.astro").read_text(encoding="utf-8")
        self.assertNotIn("verification-note", body)
        self.assertIn('Best Young Professional Staff Award', body)

    def test_publications_rss_has_actual_records(self):
        body = (ROOT / "src/pages/rss.xml.js").read_text(encoding="utf-8")
        self.assertIn("manual.publications", body)
        self.assertIn("synced", body)
        self.assertIn("<item>", body)

if __name__ == "__main__":
    unittest.main()
