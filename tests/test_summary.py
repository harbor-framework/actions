import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))

from summary import findings, summary  # noqa: E402

ANNOTATION = (
    "::error file=tasks/a%2Cb/x.md,line=2,col=5,title=harbor lint%3A acme/no-todo"
    "::50%25 done%0Anext"
)


class SummaryTest(unittest.TestCase):
    def test_findings_unescape_and_keep_the_column(self) -> None:
        self.assertEqual(
            findings(f"noise\n{ANNOTATION}\n"),
            ["tasks/a,b/x.md:2:5 [acme/no-todo]: 50% done\nnext"],
        )

    def test_no_findings(self) -> None:
        self.assertIn("0 findings", summary("", 3))

    def test_many_findings_note_the_annotation_limit(self) -> None:
        text = "\n".join([ANNOTATION] * 11)
        self.assertIn("first 10 inline annotations", summary(text, 1))

    def test_fence_outgrows_backticks_in_findings(self) -> None:
        text = ANNOTATION.replace("50%25 done", "````code````")
        self.assertIn("`````text", summary(text, 1))


if __name__ == "__main__":
    unittest.main()
