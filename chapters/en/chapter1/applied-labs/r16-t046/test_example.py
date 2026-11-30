import unittest
from example import TEMPLATE, render_prompt, validate_template

class PromptTemplateTests(unittest.TestCase):
    def test_renders_declared_values_and_keeps_data_braces_literal(self):
        self.assertEqual(render_prompt("Anjan", "safe {topic} text"), "Answer the topic: safe {topic} text\nStudent: Anjan")

    def test_missing_topic_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "topic"):
            validate_template(TEMPLATE, {"name": "Anjan"})

    def test_unknown_key_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown"):
            validate_template(TEMPLATE, {"name": "Anjan", "topic": "math", "extra": "x"})

if __name__ == "__main__":
    unittest.main()
