import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from validate_skill import validate_skill


class NumberedStepsTest(unittest.TestCase):
    def warns(self, body):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "sample.md"
            path.write_text("""---
metadata:
  name: sample
  version: "1.0.0"
  category: testing
  tags: [unit, test, example]
  author: example
  description: "Check how the skill validator handles numbered step headings."
---
""" + body, encoding="utf-8")
            _, warnings = validate_skill(path)
            return any("numbered subsections" in warning for warning in warnings)

    def test_numbered_subheading_belongs_to_steps(self):
        self.assertFalse(self.warns("## Steps\n\n### 1. Prepare\n## Expected Output\n"))

    def test_numbered_subheading_in_later_section_does_not_count(self):
        self.assertTrue(self.warns("## Steps\nDo this.\n## Examples\n### 1. Setup\n"))

    def test_inline_heading_text_does_not_count(self):
        self.assertTrue(self.warns("## Steps\nUse a heading like ### 1. Setup\n"))

    def test_steps_at_end_of_file(self):
        self.assertFalse(self.warns("## Steps\n### Setup\n### 1. Run"))
