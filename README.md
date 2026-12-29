# harfce

Python ve komut satırı için küçük, bağımlılıksız Türkçe metin araçları: harf çevirme, alfabetik sıralama ve slug.

[English summary](#english-summary)

> **Durum:** v0.1 geliştirme sürümü. Paket PyPI'da yayımlanmadı, aşağıdaki gibi GitHub'dan kurulur.

## Neden?

Python'un yerleşik işlevleri Türkçeyi bilmez:

| İşlem | Python | harfce |
|---|---|---|
| `"istanbul"` büyük harf | `ISTANBUL` | `İSTANBUL` |
| `"IŞIK"` küçük harf | `işik` | `ışık` |
| `zeytin, şeker, çay, su, cam` sıralama | `cam, su, zeytin, çay, şeker` | `cam, çay, su, şeker, zeytin` |

Tablodaki çıktılar ve bu sayfadaki örnekler [testlerde](tests/test_readme.py) çalıştırılır.

## Kurulum

Python 3.12+, [git](https://git-scm.com/) ve [uv](https://docs.astral.sh/uv/) gerekir.

Komut satırı aracı olarak:

```sh
uv tool install git+https://github.com/TITANBGG/harfce
```

uv ile yönetilen bir Python projesinde kitaplık olarak:

```sh
uv add git+https://github.com/TITANBGG/harfce
```

## Python'da kullanım

```python
>>> from harfce import lower, slugify, sort_key, upper
>>> upper("ısı iğne")
'ISI İĞNE'
>>> lower("IŞIK İSTANBUL")
'ışık istanbul'
>>> sorted(["zeytin", "şeker", "çay", "su", "cam"], key=sort_key)
['cam', 'çay', 'su', 'şeker', 'zeytin']
>>> slugify("Çığır Açan Şeyler!")
'cigir-acan-seyler'
>>> slugify("Straße 3½", separator="_")
'strasse_3_1_2'
```

## Komut satırında kullanım

```console
$ harfce upper "istanbul"
İSTANBUL
$ harfce lower "IŞIK"
ışık
$ harfce slug "Çığır Açan Şeyler!"
cigir-acan-seyler
$ harfce sort şeker çay su cam
cam
çay
su
şeker
```

Metin verilmezse standart girdi satır satır okunur:

```sh
cat isimler.txt | harfce sort
```

Girdi ve çıktı UTF-8'dir. Windows PowerShell 5.1 ise komutlar arasında metni varsayılan olarak UTF-8 aktarmaz ve `ş` gibi harfleri bozar. Orada önce oturumu UTF-8'e ayarlayın:

```powershell
$OutputEncoding = [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
Get-Content isimler.txt -Encoding UTF8 | harfce sort
```

## Bilinmesi gerekenler

- Metnin dili algılanmaz, Türkçe kural her sözcüğe uygulanır: `upper("windows")` → `WİNDOWS`.
- Rakamlar sayı değerine göre sıralanmaz: `dosya10`, `dosya2`den önce gelir.
- `slugify` Kiril gibi Latin dışı yazıları atlar. Yalnızca bu yazılardan oluşan metnin sonucu boştur.
- Sıralama, Türkçe harflerde ICU ile karşılaştırılarak test edilir. Tek bilinçli fark `Î` harfidir: `harfce` onu `î` ile aynı yere koyar.

## Benzer projeler

[trkit](https://pypi.org/project/trkit/) harf çevirme, sıralama ve slug yanında TCKN, IBAN ve plaka araçları da sunar. Dil ve ülke kapsamı geniş bir sıralama için [PyICU](https://pypi.org/project/PyICU/) daha uygundur.

## Katkı

[CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bakın.

## English summary

harfce is a small Turkish text library and command line tool for Python 3.12+, with no runtime dependencies. Python's built-in string methods ignore the Turkish dotted and dotless i, and sort `ç`, `ş` and similar letters after `z`. harfce provides:

- `upper` and `lower`: case conversion that keeps İ/i and I/ı apart
- `sort_key`: a key for `sorted` that follows the Turkish alphabet, tested against ICU
- `slugify`: ASCII slugs that convert Turkish and other Latin letters instead of dropping them
- `harfce upper`, `lower`, `slug` and `sort`: the same operations for arguments or standard input

It is not on PyPI yet. Install the command with `uv tool install git+https://github.com/TITANBGG/harfce`.

## Lisans

[MIT](LICENSE)
