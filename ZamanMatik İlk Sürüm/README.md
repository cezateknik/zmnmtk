# ZamanMatik

ZamanMatik, Türk Ceza Kanunu'ndaki dava zamanaşımı sürelerini masaüstünde pratik biçimde hesaplamak için geliştirilen bir `PyQt5` uygulamasıdır.

Uygulama içinde:

- temel zamanaşımı hesaplama akışı
- yaşa göre süre uyarlaması
- zamanaşımının durması hesaplaması
- tekli ve çoklu kesilme tarihleriyle hesaplama
- detaylı sonuç ve açıklama çıktısı

bulunur.

## Kurulum

Uygulamayı çalıştırmak ve Windows paketini oluşturmak için gereken bağımlılıkları birlikte kurun:

```bash
python -m pip install -r requirements.txt
```

## Çalıştırma

Uygulamayı proje klasöründe şu komutla başlatabilirsiniz:

```bash
python main.py
```

## Proje Yapısı

- `main.py`: uygulama giriş noktası
- `ZamanMatik.spec`: PyInstaller derleme ayarları, simge ve lisans dosyaları
- `build_release.py`: dağıtım ZIP'ini hazırlayan betik
- `ui/`: arayüz bileşenleri ve ana pencere
- `logic/`: zamanaşımı hesaplama mantığı
- `models/`: veri modelleri
- `utils/`: tarih yardımcıları
- `assets/`: simge dosyaları

## Notlar

- Uygulama `PyQt5` ile geliştirilmiştir.
- Hesaplamalar TCK m.66 ve m.67 esas alınarak yardımcı araç niteliğinde yapılır.
- Kullanıcı, çıkan sonucu mutlaka manuel olarak doğrulamalıdır.
- [GitHub kaynak kodu](https://github.com/cezateknik/zmnmtk/tree/main)

## Lisans ve Üçüncü Taraf Notları

© 2025-2026 İshak KOCATEPE

ZamanMatik ücretsiz olarak sunulur. [GNU GPLv3](LICENSE) koşullarına uyarak
programı kullanabilir, değiştirebilir ve ücretli veya ücretsiz yeniden
dağıtabilirsiniz. Yürürlükteki hukukun izin verdiği ölçüde garanti verilmez.
[Üçüncü taraf bildirimleri](THIRD_PARTY.md) ayrıca geçerlidir.

Güvenliğiniz açısından uygulamayı yalnızca resmî internet sitesinden indirmeniz tavsiye edilir.

## Windows paketi

`ZamanMatik-1.4-Windows.zip` dosyasını bir klasöre tamamen çıkarın.
Klasörün içindeki `ZamanMatik.exe` dosyasını çalıştırın. EXE'yi tek başına
taşımayın. Lisanslar, kütüphaneler ve kaynak kod aynı pakette sunulur.

Uygulamanın bu derlemeye ait kaynakları `kaynak` klasöründedir.
Qt dahil bağımlılıkların kaynak arşivleri `kaynak/upstream` içindedir.
Qt'yi değiştirmek için uygulamayı kapatın ve paket klasörünün bir kopyasını
alın. Kopyada `_internal/PyQt5/Qt5/bin` altındaki Qt DLL'lerini ve gerekirse
`_internal/PyQt5/Qt5/plugins` içindeki eklentileri uyumlu Windows x64
derlemeleriyle değiştirin. Kopyadaki EXE'yi yeniden çalıştırın.

## Yeniden derleme

Windows x64 üzerinde Python 3.12.16 (OpenSSL 3.5.10, zlib 1.4) ve
`curl.exe` kullanılmıştır. Aşağıdaki PowerShell komutlarını `main.py`
ile aynı klasörde çalıştırın. Python ortamını [uv](https://docs.astral.sh/uv/)
ile oluşturabilirsiniz.

```powershell
$venv = Join-Path $env:TEMP 'ZamanMatik-build-312'
uv venv --python 3.12.16 --managed-python $venv
uv pip install --python "$venv\Scripts\python.exe" -r requirements.txt
```

Ortamı hazırladıktan sonra amacınıza göre aşağıdaki iki komuttan **birini** çalıştırın.
Her iki komut da proje kökündeki `ZamanMatik.spec` dosyasını kullanır.
`build` ve `dist` klasörlerini temizleseniz bile bu dosya korunur.

**Yerel test:** Yalnızca uygulama klasörünü oluşturmak için:

```powershell
& "$venv\Scripts\python.exe" -m PyInstaller ZamanMatik.spec
```

`dist\ZamanMatik\ZamanMatik.exe` dosyasını kendi klasöründen çalıştırın.
Bu çıktı, dağıtım için gereken tüm kaynakları ve lisans bildirimlerini içermez.

**Dağıtım:** Uygulamayı derlemek, kaynak kodunu, `ZamanMatik.spec` dosyasını
ve ek lisans bildirimlerini ZIP paketine dahil etmek için:

```powershell
& "$venv\Scripts\python.exe" build_release.py
```

Qt eklentilerinin bulunabilmesi için sanal ortam yolunda Türkçe karakter
kullanmamak gerekir. Paketleme betiği `sources.json` içindeki arşivleri önce `upstream` içinde
arar. Eksik arşivleri indirir, SHA-256 değerlerini kontrol eder ve
`dist/ZamanMatik-1.4-Windows.zip` oluşturur. Yeniden derlemeden önce eski
çıktıyı ayrı bir klasöre taşıyın. Sürüm değişikliğinde bağımlılıkları,
kaynak arşivlerini ve ilgili lisansları birlikte güncelleyin.

29.12.2026 tarihli düzenlemede lisans bildirimleri yenilendi. Kaynaklar ve
değiştirilebilir Qt kitaplıkları Windows paketine eklendi.
