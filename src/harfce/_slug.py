"""URL'ye uygun slug üretme."""

import re
import unicodedata

from harfce._case import lower

_FRACTION_SLASH = "\u2044"

# Unicode'un temel harf ve aksana ayırmadığı Latin harfleri.
_LATIN = str.maketrans(
    {
        "ı": "i",
        "ß": "ss",
        "æ": "ae",
        "œ": "oe",
        "ø": "o",
        "ł": "l",
        "đ": "d",
        "ð": "d",
        "þ": "th",
        "ħ": "h",
        "ŋ": "n",
    }
)


def _decompose(char: str) -> str:
    decomposed = unicodedata.normalize("NFKD", char)
    # Boşluk olmasa "3½", "31⁄2" olurdu.
    return f" {decomposed} " if _FRACTION_SLASH in decomposed else decomposed


def slugify(text: str, separator: str = "-") -> str:
    """Metinden yalnızca a-z, 0-9 ve ayırıcı içeren bir slug üret.

    >>> slugify("Çığır Açan Şeyler!")
    'cigir-acan-seyler'
    >>> slugify("Merhaba Dünya", separator="_")
    'merhaba_dunya'

    Türkçe dışı Latin harfleri de karşılığına çevrilir:

    >>> slugify("Straße, Ørsted")
    'strasse-orsted'

    Latin dışı yazılar (ör. Kiril) çevrilmez, atlanır. Yalnızca bu yazılardan
    oluşan bir metnin sonucu boş olur:

    >>> slugify("Привет")
    ''
    """
    decomposed = "".join(map(_decompose, lower(text)))
    base = "".join(char for char in decomposed if not unicodedata.combining(char))
    return separator.join(re.findall(r"[a-z0-9]+", base.lower().translate(_LATIN)))
