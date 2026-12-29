"""harfce komut satırı aracı."""

import argparse
import errno
import io
import os
import sys
from collections.abc import Iterable, Iterator, Sequence
from importlib import metadata

from harfce._case import lower, upper
from harfce._slug import slugify
from harfce._sort import sort_key


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="harfce", description="Türkçe metin araçları.")
    version = f"%(prog)s {metadata.version('harfce')}"
    parser.add_argument("--version", action="version", version=version)
    commands = parser.add_subparsers(dest="command", required=True, metavar="KOMUT")
    for name, help_text in (
        ("upper", "büyük harfe çevir"),
        ("lower", "küçük harfe çevir"),
        ("slug", "URL'ye uygun slug üret"),
        ("sort", "Türk alfabesine göre sırala"),
    ):
        command = commands.add_parser(name, help=help_text, description=help_text)
        command.add_argument(
            "texts",
            nargs="*",
            metavar="METİN",
            help="işlenecek metinler; verilmezse standart girdi satır satır okunur",
        )
        if name == "slug":
            command.add_argument(
                "--separator", default="-", metavar="AYIRICI", help="varsayılan: %(default)s"
            )
    return parser


def _use_utf8_output() -> None:
    # Windows'ta yönlendirilen çıktı aksi hâlde cp1254 gibi bir kod sayfasıyla yazılır.
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", newline="\n")


def _stdin_lines() -> Iterator[str]:
    for number, line in enumerate(sys.stdin.buffer, start=1):
        try:
            yield line.decode("utf-8").removesuffix("\n").removesuffix("\r")
        except UnicodeDecodeError:
            sys.exit(f"harfce: hata: standart girdinin {number}. satırı geçerli UTF-8 değil")


def _run(options: argparse.Namespace) -> Iterable[str]:
    texts = options.texts or _stdin_lines()
    match options.command:
        case "upper":
            return map(upper, texts)
        case "lower":
            return map(lower, texts)
        case "slug":
            return (slugify(text, options.separator) for text in texts)
        case _:
            return sorted(texts, key=sort_key)


def main(argv: Sequence[str] | None = None) -> None:
    _use_utf8_output()
    options = _parser().parse_args(argv)
    try:
        for line in _run(options):
            print(line)
        sys.stdout.flush()
    except UnicodeEncodeError:
        sys.exit("harfce: hata: argüman geçerli UTF-8 değil")
    except OSError as error:
        # Çıktıyı okuyan komut (ör. head) erken kapandı. Windows bunu EINVAL ile bildirir.
        if not isinstance(error, BrokenPipeError) and error.errno != errno.EINVAL:
            raise
        # Python kapanırken kalan çıktıyı yeniden yazmayı denemesin.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        sys.exit(1)
