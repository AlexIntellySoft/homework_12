import unittest
from unittest.mock import patch

from memc_load import parse_appsinstalled, process_line


class TestMemcLoader(unittest.TestCase):

    def test_parse_valid(self):
        line = "idfa\tabc\t55.5\t42.2\t1,2,3"

        app = parse_appsinstalled(line)

        self.assertEqual(app.dev_type, "idfa")
        self.assertEqual(app.dev_id, "abc")
        self.assertEqual(app.apps, [1, 2, 3])


    def test_parse_invalid(self):
        result = parse_appsinstalled("bad line")

        self.assertIsNone(result)


    @patch("memc_load.insert_appsinstalled")
    def test_process_line(self, mock_insert):

        mock_insert.return_value = True

        success, error = process_line(
            "idfa\tabc\t55.5\t42.2\t1,2",
            {"idfa": "127.0.0.1:33013"},
            True
        )

        self.assertTrue(success)
        self.assertFalse(error)


if __name__ == "__main__":
    unittest.main()