"""Türk alfabesine göre sıralama."""

import unicodedata

from harfce._case import lower

type SortKey = tuple[tuple[tuple[int, int], ...], tuple[str, ...], tuple[bool, ...]]

# q, w ve x Türk alfabesinde yoktur, Latin alfabesindeki yerlerine konur.
_RANK = {letter: rank for rank, letter in enumerate("abcçdefgğhıijklmnoöpqrsştuüvwxyz")}

_SPACE, _PUNCTUATION, _NUMBER, _TURKISH, _OTHER_LETTER = range(5)
_GROUPS = {"Z": _SPACE, "C": _SPACE, "P": _PUNCTUATION, "S": _PUNCTUATION, "N": _NUMBER}


def sort_key(text: str) -> SortKey:
    """Metni Türk alfabesine göre sıralamak için anahtar üret.

    >>> sorted(["zeytin", "şeker", "çay", "su", "cam"], key=sort_key)
    ['cam', 'çay', 'su', 'şeker', 'zeytin']

    Şapka ve diğer aksanlar, ardından büyük harf yalnızca eşitliği bozar.
    Aksansız harf aksanlıdan, küçük harf büyükten önce gelir:

    >>> sorted(["kara", "kâr", "Kar", "kar"], key=sort_key)
    ['kar', 'Kar', 'kâr', 'kara']

    Boşluk, noktalama, rakam ve harf bu sırayla gelir. Rakamlar sayı değerine
    göre değil, tek tek karşılaştırılır:

    >>> sorted(["dosya2", "dosya10"], key=sort_key)
    ['dosya10', 'dosya2']

    Türkçe harf, rakam ve boşlukta sıra ICU'nun Türkçe sıralamasıyla aynıdır.
    Tek fark Î'dir: ICU onu I ile, bu işlev î gibi i ile aynı yere koyar.

    Latin dışındaki harfler z'den sonra, kod noktası sırasıyla gelir.
    """
    letters: list[tuple[int, int]] = []
    accents: list[str] = []
    capitals: list[bool] = []
    for char in unicodedata.normalize("NFC", text):
        if unicodedata.combining(char) and accents:
            accents[-1] += char
            continue
        small = lower(char)
        base, marks = small, ""
        if small not in _RANK:
            decomposed = unicodedata.normalize("NFD", small)
            base, marks = decomposed[0], decomposed[1:]
        if base in _RANK:
            letters.append((_TURKISH, _RANK[base]))
        else:
            group = _GROUPS.get(unicodedata.category(base)[0], _OTHER_LETTER)
            letters.append((group, ord(base)))
        accents.append(marks)
        capitals.append(small != char)
    return tuple(letters), tuple(accents), tuple(capitals)
