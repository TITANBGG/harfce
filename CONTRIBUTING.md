# Katkı rehberi

Hata bildirimi, öneri ve kod katkısı için teşekkürler. Issue ve PR'ları Türkçe veya İngilizce yazabilirsiniz.

*Issues and pull requests in English are welcome.*

## Hata bildirme

[Issue açarken](https://github.com/TITANBGG/harfce/issues) girdiyi, beklediğiniz çıktıyı ve aldığınız çıktıyı yazın. Örneklerde gerçek kişilere ait veri kullanmayın.

Yeni bir özellik için kod yazmadan önce issue açın, kapsamı orada konuşalım.

## Kurulum

[git](https://git-scm.com/) ve [uv](https://docs.astral.sh/uv/) gerekir. Doğrudan yazma izniniz yoksa önce depoyu fork edin ve kendi fork'unuzu klonlayın.

```sh
git clone https://github.com/TITANBGG/harfce
cd harfce
uv sync
uv run pytest
```

## Değişiklik yapma

1. Güncel `main` dalından yeni bir dal açın. Her dal tek bir işi içersin.
2. Önce testi yazın ve beklediğiniz nedenle başarısız olduğunu görün. Sonra testi geçiren kodu yazın.
3. Bütün kontrolleri çalıştırın:

   ```sh
   uv sync --locked
   uv run ruff check .
   uv run ruff format --check .
   uv run mypy
   uv run pytest
   ```

4. PR açın. Neyi neden değiştirdiğinizi yazın ve ilgili issue'yu `Closes #12` biçiminde bağlayın.

PR ancak CI yeşilse birleştirilir. Projenin bütün kuralları [AGENTS.md](AGENTS.md) dosyasındadır.

## ICU karşılaştırması

Sıralamayı ICU ile karşılaştıran test yalnızca Linux'ta kurulan PyICU'yu kullanır, diğer sistemlerde atlanır. CI bu testi her PR'da çalıştırır. Debian veya Ubuntu'da yerelde çalıştırmak için:

```sh
sudo apt-get install libicu-dev pkg-config g++
uv sync --locked --group icu
uv run --group icu pytest tests/test_sort_icu.py
```
