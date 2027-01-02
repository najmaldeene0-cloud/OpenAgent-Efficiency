#!/usr/bin/env python3
"""Stdlib regression tests for the A1/A3 traceability checker helpers."""
import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts/validate_a1_a3_traceability.py"
spec = importlib.util.spec_from_file_location("traceability_checker", MODULE_PATH)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class CheckerRegressionTests(unittest.TestCase):
    def test_semicolon_is_not_a_gate_list_terminator(self):
        self.assertEqual(checker.primary_gates("U-02 (partial); opt-in scope → U-03 (partial)"),
                         {"U-02", "U-03"})

    def test_u13_test_command_reference_is_not_primary(self):
        cell = "U-10 (primary); A3 §8/§9 test-command references also point to U-13"
        self.assertEqual(checker.primary_gates(cell), {"U-10"})

    def test_u13_explicit_cross_reference_phrase_variants(self):
        self.assertTrue(checker.is_cross_reference_only("cross-reference only"))
        self.assertTrue(checker.is_cross_reference_only(
            "This cross-reference is not A3-U-09's primary mapping."
        ))
        self.assertTrue(checker.is_cross_reference_only(
            "This is a cross reference, not the primary mapping."
        ))
        self.assertFalse(checker.is_cross_reference_only("Primary mapping to U-10."))

    def test_x1_one_to_one_paraphrase_rejected(self):
        with self.assertRaises(checker.InvalidDocument):
            checker.reject_equivalence(["U-04", "A3-U-01", "one-to-one mapping, full scope"], "U-04")

    def test_x2_html_entity_colon_rejected(self):
        with self.assertRaises(checker.InvalidDocument):
            checker.reject_equivalence(["U-04", "A3-U-01", "1&#58;1"], "U-04")

    def test_x3_zero_width_space_rejected(self):
        with self.assertRaises(checker.InvalidDocument):
            checker.reject_equivalence(["U-04", "A3-U-01", "1\u200b:1"], "U-04")

    def test_x4_equiv_abbreviation_rejected(self):
        with self.assertRaises(checker.InvalidDocument):
            checker.reject_equivalence(["U-04", "A3-U-01", "EQUIV, full scope"], "U-04")

    def test_x5_semantic_relabel_is_not_lexically_provable(self):
        # The checker compares declared labels; human review must judge whether
        # an internally consistent label is substantively true.
        self.assertEqual(checker.disposition("RELATED", "spec", "A3-U-01"), "RELATED")

    def test_escaped_and_code_span_pipes_parse_safely(self):
        self.assertEqual(checker.split_row(r"| a | note with a\|b and `x|y` |"), 
                         ["a", r"note with a\|b and `x|y`", ""])

    def test_ordinary_semicolon_does_not_hide_later_gate(self):
        self.assertEqual(checker.primary_gates("U-02 (partial); additional scope U-03"),
                         {"U-02", "U-03"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
