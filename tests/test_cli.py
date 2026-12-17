import pytest

from calculator.cli import main


def test_cli_add_integers(capsys):
    assert main(["add", "2", "3"]) == 0
    assert capsys.readouterr().out.strip() == "5"


def test_cli_add_floats(capsys):
    assert main(["add", "0.5", "0.25"]) == 0
    assert capsys.readouterr().out.strip() == "0.75"


def test_cli_rejects_unknown_operation():
    with pytest.raises(SystemExit) as excinfo:
        main(["frobnicate", "1", "2"])
    assert excinfo.value.code == 2


def test_cli_rejects_non_number():
    with pytest.raises(SystemExit) as excinfo:
        main(["add", "one", "2"])
    assert excinfo.value.code == 2


@pytest.mark.parametrize("text", ["nan", "inf", "-inf"])
def test_cli_rejects_non_finite(text):
    with pytest.raises(SystemExit) as excinfo:
        main(["add", "--", text, "1"])
    assert excinfo.value.code == 2


def test_cli_accepts_negative_after_separator(capsys):
    assert main(["add", "--", "-1e3", "2"]) == 0
    assert capsys.readouterr().out.strip() == "-998.0"
