"""Tests for the top-level --version flag."""

from importlib import metadata

import pytest
from typer.testing import CliRunner

from zotlib.cli import app

runner = CliRunner()
EXPECTED = f"zotlib {metadata.version('zotlib')}\n"


@pytest.mark.parametrize("flag", ["--version", "-V"])
def test_prints_the_installed_version(flag: str) -> None:
    result = runner.invoke(app, [flag])
    assert result.exit_code == 0
    assert result.output == EXPECTED


def test_answers_before_the_rest_of_the_line_is_read() -> None:
    result = runner.invoke(app, ["--version", "no-such-command"])
    assert result.exit_code == 0
    assert result.output == EXPECTED
