# AGENTS.md

Bu depoda çalışan kişiler ve yapay zekâ ajanları için kurallar.

## Kurallar

1. Her iş ayrı bir dalda ve ayrı bir PR'da yapılır. `main` dalına doğrudan push yapılmaz.
2. Önce test yazılır: test beklenen nedenle başarısız olur, sonra onu geçiren kod yazılır.
3. CI yeşil olmadan PR birleştirilmez. Testi silmek, atlamak veya gevşetmek çözüm değildir.
4. Boş veya yapay PR ve issue açılmaz. Her biri gerçek bir ihtiyacı karşılar.
5. Sır ve kişisel veri commit edilmez: anahtar, token, parola, `.env`, kişisel e-posta, gerçek kişilere ait örnek veri.

## Kontroller

PR açmadan önce hepsi geçmelidir:

```sh
uv sync --locked
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```

## Proje sınırları

- Python 3.12 ve üstü desteklenir.
- Çalışma zamanı bağımlılığı eklenmez. Geliştirme araçları `dev` grubuna eklenir.
- Kod `src/harfce/`, testler `tests/` altındadır. Herkese açık işlevlerin tip bilgisi olur.
- v0.1 kapsamı [README.md](README.md) dosyasındadır. Kapsam değişikliği önce issue'da konuşulur.
