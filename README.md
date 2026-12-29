# harfce

Python için küçük, bağımlılıksız Türkçe metin araçları.

> **Durum:** Geliştirme aşamasında. Aşağıdakilerden şu an Python işlevleri ile `harfce upper`, `harfce lower` ve `harfce slug` komutları hazır. Paket PyPI'da yayımlanmadı.

## v0.1 hedefi

- `upper` ve `lower`: İ/i ve I/ı ayrımını koruyan harf çevirme
- `sort_key`: Türk alfabesine göre sıralama
- `slugify`: URL'ye uygun metin üretme
- `harfce` komutu: aynı işlemler komut satırında, argümandan veya standart girdiden

Çalışma zamanı bağımlılığı olmayacak. Başlık biçimi, kimlik/IBAN doğrulama ve kök/ek analizi kapsam dışında.

## Geliştirme

Python 3.12+ ve [uv](https://docs.astral.sh/uv/) gerekir. Depo klasöründe:

```sh
uv sync
uv run pytest
```

Tüm kontroller ve katkı kuralları için [AGENTS.md](AGENTS.md) dosyasına bakın.

## Lisans

[MIT](LICENSE)
