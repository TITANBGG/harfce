import re
import sys
import unicodedata

import pytest

import harfce


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Çığır Açan Şeyler!", "cigir-acan-seyler"),
        ("IĞDIR", "igdir"),
        ("İzmir", "izmir"),
        ("kâğıt", "kagit"),
        ("Ankara'nın", "ankara-nin"),
        ("Ankara’nın", "ankara-nin"),
        ("Straße", "strasse"),
        ("Ørsted", "orsted"),
        ("Æsir", "aesir"),
        ("Łódź", "lodz"),
        ("œuvre", "oeuvre"),
        ("3½ gün", "3-1-2-gun"),
        ("100 m²", "100-m2"),
        ("  --Merhaba,   Dünya--  ", "merhaba-dunya"),
        ("Привет", ""),
        ("", ""),
    ],
)
def test_slugify(text: str, expected: str) -> None:
    assert harfce.slugify(text) == expected


@pytest.mark.parametrize(
    ("separator", "expected"),
    [
        ("_", "merhaba_dunya"),
        ("", "merhabadunya"),
        ("--", "merhaba--dunya"),
        ("\\1", "merhaba\\1dunya"),
    ],
)
def test_separator(separator: str, expected: str) -> None:
    assert harfce.slugify(" Merhaba, Dünya! ", separator=separator) == expected


def test_composed_and_decomposed_text_give_the_same_slug() -> None:
    text = "Iğdır ŞİŞLİ Âlî çöğür"
    nfc, nfd = (unicodedata.normalize(form, text) for form in ("NFC", "NFD"))
    assert harfce.slugify(nfc) == harfce.slugify(nfd) == "igdir-sisli-ali-cogur"


def test_output_is_always_url_safe() -> None:
    chars = map(chr, range(sys.maxunicode + 1))
    every_character = " ".join(c for c in chars if unicodedata.category(c)[0] != "C")
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", harfce.slugify(every_character))
