import unittest

from engine.buffers import (
    BufferError,
    asks_stream_question,
    build_fields,
    totals,
)


class BufferRowTests(unittest.TestCase):
    def test_buffer_and_application_acres(self):
        # Buffers!G7 = SUM(C7:F7), H7 = B7 - G7
        fields = build_fields([
            {"field_no": "1", "total_acres": "100", "fs": "5", "fb": "2.5", "rfb": "1", "olea": "1.5"},
        ])
        self.assertEqual(len(fields), 1)
        self.assertAlmostEqual(fields[0].total_buffer_acres, 10.0)
        self.assertAlmostEqual(fields[0].application_acres, 90.0)

    def test_blank_buffer_columns_count_as_zero(self):
        fields = build_fields([{"field_no": "2", "total_acres": "40", "fs": "", "fb": "", "rfb": "", "olea": ""}])
        self.assertAlmostEqual(fields[0].total_buffer_acres, 0.0)
        self.assertAlmostEqual(fields[0].application_acres, 40.0)

    def test_empty_rows_are_skipped(self):
        fields = build_fields([
            {"field_no": "1", "total_acres": "10"},
            {"field_no": "", "total_acres": ""},
            {},
        ])
        self.assertEqual(len(fields), 1)

    def test_total_acres_required(self):
        with self.assertRaises(BufferError):
            build_fields([{"field_no": "3", "total_acres": "", "fs": "2"}])

    def test_buffers_cannot_exceed_field(self):
        with self.assertRaises(BufferError):
            build_fields([{"field_no": "4", "total_acres": "10", "olea": "12"}])

    def test_non_numeric_acres_rejected(self):
        with self.assertRaises(BufferError):
            build_fields([{"field_no": "5", "total_acres": "twenty"}])

    def test_negative_acres_rejected(self):
        with self.assertRaises(BufferError):
            build_fields([{"field_no": "6", "total_acres": "10", "fs": "-1"}])


class AreaTotalTests(unittest.TestCase):
    def test_totals_sum_every_field(self):
        fields = build_fields([
            {"field_no": "1", "total_acres": "100", "fs": "10"},
            {"field_no": "2", "total_acres": "50", "olea": "5"},
        ])
        result = totals(fields)
        self.assertEqual(result.field_count, 2)
        self.assertAlmostEqual(result.total_acres, 150.0)
        self.assertAlmostEqual(result.total_buffer_acres, 15.0)
        self.assertAlmostEqual(result.application_acres, 135.0)


class StreamQuestionTests(unittest.TestCase):
    def test_west_texas_asks_stream_question(self):
        self.assertTrue(asks_stream_question("<25.0 inches"))

    def test_east_texas_column_left_blank(self):
        self.assertFalse(asks_stream_question(">25.0 inches"))
        self.assertFalse(asks_stream_question(None))


if __name__ == "__main__":
    unittest.main()
