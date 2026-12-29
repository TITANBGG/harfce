import errno
import os
import subprocess
import sys
import sysconfig
from importlib import metadata
from pathlib import Path

import pytest

from harfce import _cli

SCRIPT = Path(sysconfig.get_path("scripts")) / ("harfce.exe" if os.name == "nt" else "harfce")


def run(*args: str, stdin: bytes = b"") -> subprocess.CompletedProcess[bytes]:
    # cp1254, Windows'ta yönlendirilen çıktının varsayılan kodlamasını her sistemde taklit eder.
    env = os.environ | {"PYTHONIOENCODING": "cp1254"}
    command = [sys.executable, "-m", "harfce", *args]
    return subprocess.run(command, input=stdin, capture_output=True, env=env, timeout=30)


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (["upper", "istanbul"], "İSTANBUL\n"),
        (["lower", "IŞIK"], "ışık\n"),
        (["upper", "ısı", "iğne yaprak"], "ISI\nİĞNE YAPRAK\n"),
        (["upper", ""], "\n"),
        (["slug", "Çığır Açan Şeyler!"], "cigir-acan-seyler\n"),
        (["slug", "--separator", "_", "Merhaba Dünya"], "merhaba_dunya\n"),
    ],
)
def test_arguments(args: list[str], expected: str) -> None:
    result = run(*args)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected.encode(), b"")


@pytest.mark.parametrize(
    ("stdin", "expected"),
    [
        ("ışık\n\niğne\n", "IŞIK\n\nİĞNE\n"),
        ("ışık\r\niğne", "IŞIK\nİĞNE\n"),
        ("", ""),
    ],
)
def test_standard_input(stdin: str, expected: str) -> None:
    result = run("upper", stdin=stdin.encode())
    assert (result.returncode, result.stdout, result.stderr) == (0, expected.encode(), b"")


def test_slug_keeps_one_output_line_per_input_line() -> None:
    result = run("slug", stdin="Bir Şey\n!!!\nİki\n".encode())
    assert (result.returncode, result.stdout) == (0, b"bir-sey\n\niki\n")


@pytest.mark.parametrize(
    ("args", "stdin", "expected"),
    [
        ([], "şeker\nçay\nsu\ncam\n", "cam\nçay\nsu\nşeker\n"),
        (["şeker", "çay", "su", "cam"], "", "cam\nçay\nsu\nşeker\n"),
        # Yinelenen ve boş satırlar, CRLF ve satır sonu olmayan son satır
        ([], "su\r\n\r\nçay\r\nsu\r\ncam", "\ncam\nçay\nsu\nsu\n"),
        ([], "", ""),
    ],
)
def test_sort(args: list[str], stdin: str, expected: str) -> None:
    result = run("sort", *args, stdin=stdin.encode())
    assert (result.returncode, result.stdout, result.stderr) == (0, expected.encode(), b"")


def test_invalid_utf8_input_is_a_short_error() -> None:
    result = run("upper", stdin=b"iyi\n\xff\n")
    assert result.returncode == 1
    message = "harfce: hata: standart girdinin 2. satırı geçerli UTF-8 değil"
    assert result.stderr.decode().splitlines() == [message]


def test_invalid_utf8_argument_is_a_short_error(capsys: pytest.CaptureFixture[str]) -> None:
    # Linux, argümandaki geçersiz baytları bu biçimde (surrogateescape) verir.
    with pytest.raises(SystemExit) as error:
        _cli.main(["upper", "\udcff"])
    assert error.value.code == "harfce: hata: argüman geçerli UTF-8 değil"
    assert capsys.readouterr().out == ""


def test_other_output_errors_are_not_hidden(monkeypatch: pytest.MonkeyPatch) -> None:
    def disk_full(*_: object) -> None:
        raise OSError(errno.ENOSPC, "disk dolu")

    monkeypatch.setattr("builtins.print", disk_full)
    with pytest.raises(OSError, match="disk dolu"):
        _cli.main(["upper", "a"])


def test_closed_output_pipe_is_silent() -> None:
    # harfce upper < dosya | head -1
    command = [sys.executable, "-m", "harfce", "upper"]
    pipe = subprocess.PIPE
    with subprocess.Popen(command, stdin=pipe, stdout=pipe, stderr=pipe) as process:
        assert process.stdin and process.stdout and process.stderr
        process.stdout.close()
        process.stdin.write(b"satir\n")
        process.stdin.close()
        assert process.stderr.read() == b""


@pytest.mark.parametrize("args", [[], ["yok"], ["upper", "--yok"]])
def test_wrong_usage_exits_with_2(args: list[str]) -> None:
    result = run(*args)
    assert result.returncode == 2
    assert result.stderr.startswith(b"usage: harfce")


def test_version() -> None:
    assert run("--version").stdout.decode().split() == ["harfce", metadata.version("harfce")]


def test_installed_script_shows_help() -> None:
    result = subprocess.run([SCRIPT, "--help"], capture_output=True, timeout=30)
    assert result.returncode == 0
    assert "upper" in result.stdout.decode()
