"""README'deki örnekleri çalıştırır, böylece belge ile davranış ayrışamaz."""

import doctest
import re
import shlex
from pathlib import Path

import pytest

import harfce
from harfce import _cli

README = (Path(__file__).parent.parent / "README.md").read_text(encoding="utf-8")


def code_blocks(language: str) -> list[str]:
    return re.findall(rf"^```{language}\n(.*?)^```$", README, re.MULTILINE | re.DOTALL)


def test_python_examples() -> None:
    examples = "\n".join(code_blocks("python"))
    test = doctest.DocTestParser().get_doctest(examples, {}, "README.md", "README.md", 0)
    results = doctest.DocTestRunner().run(test)
    assert results.attempted > 0
    assert results.failed == 0


def test_console_examples(capsys: pytest.CaptureFixture[str]) -> None:
    sessions = re.findall(
        r"^\$ harfce (.*)\n((?:[^$].*\n)*)", "".join(code_blocks("console")), re.MULTILINE
    )
    assert sessions
    for arguments, expected in sessions:
        _cli.main(shlex.split(arguments))
        assert capsys.readouterr().out == expected


def test_comparison_table() -> None:
    words = ["zeytin", "şeker", "çay", "su", "cam"]
    rows = [
        ('`"istanbul"` büyük harf', "istanbul".upper(), harfce.upper("istanbul")),
        ('`"IŞIK"` küçük harf', "IŞIK".lower(), harfce.lower("IŞIK")),
        (
            f"`{', '.join(words)}` sıralama",
            ", ".join(sorted(words)),
            ", ".join(sorted(words, key=harfce.sort_key)),
        ),
    ]
    table = "\n".join(f"| {name} | `{python}` | `{ours}` |" for name, python, ours in rows)
    assert table in README
