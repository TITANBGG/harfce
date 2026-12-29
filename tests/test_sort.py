import unicodedata

import pytest

import harfce

ALPHABET = "abcçdefgğhıijklmnoöpqrsştuüvwxyz"


def test_alphabet_order() -> None:
    assert "".join(sorted(reversed(ALPHABET), key=harfce.sort_key)) == ALPHABET


def test_uppercase_letters_follow_the_same_order() -> None:
    upper = "ABCÇDEFGĞHIİJKLMNOÖPQRSŞTUÜVWXYZ"
    assert "".join(sorted(reversed(upper), key=harfce.sort_key)) == upper


@pytest.mark.parametrize(
    "expected",
    [
        ["cam", "çay", "su", "şeker", "zeytin"],
        ["ılık", "ırmak", "ilik", "İzmir"],
        # Şapka ve büyük harf yalnızca harfler eşitse sırayı belirler.
        ["kar", "Kar", "kâr", "kara"],
        ["a", "a b", "a1", "ab"],
        # Boşluk, noktalama, rakam, harf
        [" ", "-", "1", "a"],
        ["dosya1", "dosya10", "dosya2"],
        ["", "a"],
        # Î, ICU'dan farklı olarak î ile aynı harf sayılır.
        ["ı", "I", "i", "İ", "î", "Î", "j"],
    ],
)
def test_sorts_words(expected: list[str]) -> None:
    assert sorted(reversed(expected), key=harfce.sort_key) == expected


def test_accented_foreign_letters_sort_with_their_base_letter() -> None:
    assert sorted(["cafz", "café", "cafe"], key=harfce.sort_key) == ["cafe", "café", "cafz"]


@pytest.mark.parametrize("text", ["ÇĞİÖŞÜ çğıöşü", "kâğıt", "Âlî", "ş\u0302"])
def test_composed_and_decomposed_text_share_a_key(text: str) -> None:
    nfc, nfd = (unicodedata.normalize(form, text) for form in ("NFC", "NFD"))
    assert nfc != nfd
    assert harfce.sort_key(nfc) == harfce.sort_key(nfd)
