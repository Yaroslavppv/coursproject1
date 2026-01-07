from unittest.mock import MagicMock, mock_open, patch

import pandas as pd

from src.decorators import write_report


def test_write_reports():
    mock_data = pd.DataFrame([{"One": "Two"}])
    mock_data.to_json = MagicMock()
    test_filename = "test_report.json"

    @write_report(filename=test_filename)
    def sample_function():
        return mock_data

    with patch("builtins.open", mock_open()) as mocked_file:
        result = sample_function()
        assert isinstance(result, pd.DataFrame)
        assert result.equals(mock_data)
        mocked_file.assert_called_once_with(test_filename, "a", encoding="utf-8")
        mock_data.to_json.assert_called_once_with(test_filename, orient="records", force_ascii=False, indent=4)


def test_write_report_default_filename():
    mock_data = MagicMock(spec=pd.DataFrame)

    @write_report()
    def another_function():
        return mock_data

    with patch("builtins.open", mock_open()):
        another_function()
        assert mock_data.to_json.called
