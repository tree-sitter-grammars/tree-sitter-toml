from unittest import TestCase

from tree_sitter import Language, Parser
import tree_sitter_toml


class TestLanguage(TestCase):
    def test_can_load_grammar(self):
        try:
            Parser(Language(tree_sitter_toml.language()))
        except Exception:
            self.fail("Error loading TOML grammar")

    def test_multiline_basic_string_line_continuation_with_horizontal_space(self):
        parser = Parser(Language(tree_sitter_toml.language()))
        for padding in (b" ", b"\t", b" \t "):
            for newline in (b"\n", b"\r\n"):
                with self.subTest(padding=padding, newline=newline):
                    text = b'key = """first\\' + padding + newline + b'  second"""'
                    root = parser.parse(text).root_node
                    self.assertFalse(root.has_error, root)
                    string = root.named_children[0].named_children[1]
                    escape = string.named_children[0]
                    self.assertEqual(escape.type, "escape_sequence")
                    self.assertEqual(escape.text, b"\\" + padding + newline)
