"""Tests for attune.action module."""

import json
import logging
from io import StringIO
from unittest.mock import Mock, patch

import pytest

from attune.action import read_params, run_action


class TestReadParams:
    def test_reads_json_from_stdin(self):
        with patch("sys.stdin", StringIO('{"name": "World", "count": 3}')):
            params = read_params()
        assert params == {"name": "World", "count": 3}

    def test_empty_stdin_returns_empty_dict(self):
        with patch("sys.stdin", StringIO("")):
            params = read_params()
        assert params == {}

    def test_whitespace_only_returns_empty_dict(self):
        with patch("sys.stdin", StringIO("   \n  ")):
            params = read_params()
        assert params == {}


class TestRunAction:
    def test_simple_action_with_kwargs(self, capsys):
        def my_action(name: str, greeting: str = "Hello"):
            return {"message": f"{greeting}, {name}!"}

        with patch("sys.stdin", StringIO('{"name": "Attune", "greeting": "Hi"}')):
            with pytest.raises(SystemExit) as exc_info:
                run_action(my_action)
        assert exc_info.value.code == 0
        output = json.loads(capsys.readouterr().out)
        assert output == {"message": "Hi, Attune!"}

    def test_extra_params_are_dropped(self, capsys):
        def my_action(name: str):
            return {"name": name}

        with patch("sys.stdin", StringIO('{"name": "Test", "extra": "ignored"}')):
            with pytest.raises(SystemExit) as exc_info:
                run_action(my_action)
        assert exc_info.value.code == 0
        output = json.loads(capsys.readouterr().out)
        assert output == {"name": "Test"}

    def test_kwargs_receives_all_params(self, capsys):
        def my_action(**kwargs):
            return {"keys": sorted(kwargs.keys())}

        with patch("sys.stdin", StringIO('{"a": 1, "b": 2, "c": 3}')):
            with pytest.raises(SystemExit) as exc_info:
                run_action(my_action)
        assert exc_info.value.code == 0
        output = json.loads(capsys.readouterr().out)
        assert output == {"keys": ["a", "b", "c"]}

    def test_action_returning_none_emits_empty_dict(self, capsys):
        def my_action():
            return None

        with patch("sys.stdin", StringIO("{}")):
            with pytest.raises(SystemExit) as exc_info:
                run_action(my_action)
        assert exc_info.value.code == 0
        output = json.loads(capsys.readouterr().out)
        assert output == {}

    def test_missing_required_param_is_logged(self, capsys, caplog):
        def my_action(url: str):
            return {"url": url}

        with patch("sys.stdin", StringIO("{}")):
            with pytest.raises(SystemExit) as exc_info:
                run_action(my_action)
        assert exc_info.value.code == 1
        assert capsys.readouterr().out == ""
        assert "missing 1 required positional argument: 'url'" in caplog.text

    def test_action_exception_is_logged(self, capsys, caplog):
        def my_action(name: str = "x"):
            raise ValueError("something went wrong")

        with patch("sys.stdin", StringIO("{}")):
            with pytest.raises(SystemExit) as exc_info:
                run_action(my_action)
        assert exc_info.value.code == 1
        assert capsys.readouterr().out == ""
        assert caplog.record_tuples == [("attune.action", logging.ERROR, "Action failed")]
        assert "ValueError: something went wrong" in caplog.text

    @pytest.mark.parametrize(("handler_result", "exit_status"), [(None, 1), (7, 7), (0, 0)])
    def test_custom_exception_handler(self, handler_result, exit_status, capsys, caplog):
        error = ValueError("something went wrong")
        handle_exception = Mock(return_value=handler_result)

        def my_action():
            raise error

        with patch("sys.stdin", StringIO("{}")), pytest.raises(SystemExit) as exc_info:
            run_action(my_action, on_exception=handle_exception)

        assert exc_info.value.code == exit_status
        handle_exception.assert_called_once_with(error)
        assert capsys.readouterr().out == ""
        assert not caplog.records

    def test_catch_exceptions_false_raises(self, capsys, caplog):
        handle_exception = Mock()

        def my_action():
            raise RuntimeError("boom")

        with patch("sys.stdin", StringIO("{}")), pytest.raises(RuntimeError, match="boom"):
            run_action(my_action, catch_exceptions=False, on_exception=handle_exception)

        handle_exception.assert_not_called()
        assert capsys.readouterr().out == ""
        assert not caplog.records
