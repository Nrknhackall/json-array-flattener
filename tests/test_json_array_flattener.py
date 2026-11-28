import json
import tempfile
import unittest
from pathlib import Path

from json_array_flattener import array_to_jsonl


class ConversionTests(unittest.TestCase):
    def test_objects_to_compact_lines(self):
        self.assertEqual(array_to_jsonl('[{"a": 1}, {"b": 2}]'), '{"a":1}\n{"b":2}\n')

    def test_unicode_preserved(self):
        self.assertEqual(array_to_jsonl('["東京"]'), '"東京"\n')

    def test_mixed_scalars_and_arrays(self):
        lines = array_to_jsonl('[null, true, 4, "x", [1, 2]]').splitlines()
        self.assertEqual([json.loads(line) for line in lines], [None, True, 4, "x", [1, 2]])

    def test_empty_array_is_empty_output(self):
        self.assertEqual(array_to_jsonl("[]"), "")

    def test_non_array_root_fails(self):
        with self.assertRaisesRegex(ValueError, "root must be an array"):
            array_to_jsonl('{"a":1}')

    def test_invalid_json_fails(self):
        with self.assertRaises(json.JSONDecodeError):
            array_to_jsonl('[1,')

    def test_non_finite_number_fails_when_serializing(self):
        with self.assertRaises(ValueError):
            array_to_jsonl("[NaN]")


if __name__ == "__main__":
    unittest.main()
