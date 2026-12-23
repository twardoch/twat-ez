# this_file: tests/test_cli.py
"""CLI tests for twat-ez."""

import subprocess
import sys
from unittest.mock import patch

import pytest

import twat_ez
from twat_ez import __main__ as cli


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (["--help"], "twat-ez"),
        (["info", "--help"], "info"),
        (["py-needs", "--help"], "--cmd"),
        (["version"], "."),
        (["info"], "twat-ez"),
        (["py-needs"], "py_needs"),
    ],
)
def test_module(args: list[str], expected: str) -> None:
    result = subprocess.run([sys.executable, "-m", "twat_ez", *args], capture_output=True, text=True, check=True)
    assert expected in result.stdout


def test_plugin_preserves_numeric_executable_name(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "argv", ["twat ez", "py-needs", "--cmd", "2024_01"])
    with patch.object(twat_ez.py_needs, "which", return_value=None) as which:
        twat_ez.main()
    which.assert_called_once_with("2024_01")


def test_verbose_false_omits_traceback(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.delenv("TWAT_DEBUG", raising=False)
    monkeypatch.setattr(sys, "argv", ["twat-ez-py-needs", "--url", "example", "--verbose=false"])
    with (
        patch.object(twat_ez.py_needs, "download_url", side_effect=RuntimeError("failed")),
        pytest.raises(SystemExit) as exc,
    ):
        cli.cmd_py_needs()
    assert exc.value.code == 1
    assert capsys.readouterr().err == "Error: failed\n"


@pytest.mark.parametrize("option", ["--unknown", "-m"])
def test_bad_option_prevents_download(monkeypatch: pytest.MonkeyPatch, option: str) -> None:
    monkeypatch.setattr(sys, "argv", ["twat-ez", "py-needs", "--url", "example", option, "2"])
    with (
        patch.object(twat_ez.py_needs, "download_url", return_value="content") as download,
        pytest.raises(SystemExit) as exc,
    ):
        cli.main()
    download.assert_not_called()
    assert exc.value.code == 2


def test_help_prevents_download(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(sys, "argv", ["twat-ez-py-needs", "--url", "example", "--mode", "2", "--help"])
    with patch.object(twat_ez.py_needs, "download_url", return_value="content") as download:
        cli.cmd_py_needs()
    download.assert_not_called()
    assert "--url" in capsys.readouterr().out
