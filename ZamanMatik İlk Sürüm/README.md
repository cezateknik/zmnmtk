# ZamanMatik

ZamanMatik, Türk Ceza Kanunu'ndaki dava zamanaşımı sürelerini masaüstünde pratik biçimde hesaplamak için geliştirilen bir `PyQt5` uygulamasıdır.

Uygulama içinde:

- temel zamanaşımı hesaplama akışı
- yaşa göre süre uyarlaması
- zamanaşımının durması hesaplaması
- tekli ve çoklu kesilme tarihleriyle hesaplama
- detaylı sonuç ve açıklama çıktısı

bulunur.

## Kaynak koddan çalıştırma

GitHub'dan indirdiğiniz kaynak kod klasöründe `ZamanMatik.exe` bulunmaz.
Bu klasörde `main.py` ile çalışabilirsiniz. EXE yalnızca Windows derlemesi
sonrasında `dist/ZamanMatik/` altında oluşur.

Uygulamayı çalıştırmak ve Windows paketini oluşturmak için gereken bağımlılıkları birlikte kurun:

```bash
python -m pip install -r requirements.txt
```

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

## Hazır Windows paketini kullanma

Bu adım yalnızca hazır `ZamanMatik-1.4-Windows.zip` paketini indirdiyseniz
geçerlidir. ZIP'in tamamını çıkarın ve `ZamanMatik/ZamanMatik.exe` dosyasını
çalıştırın. EXE'yi yanındaki klasörlerden ayırmayın.

Uygulamanın bu derlemeye ait kaynakları `kaynak` klasöründedir.
[Qt 5.15.2, PyQt5 5.15.11 ve PyQt5-sip 12.20.2 kaynaklarını ücretsiz indirin](https://github.com/cezateknik/zmnmtk/releases/tag/qt-pyqt5-5.15.2-kaynak).
Bu bağlantı EXE değil, kitaplıkların kaynak kodlarını içerir. Diğer paketlenmiş
kaynak arşivleri `kaynak/upstream` içindedir.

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
`dist/ZamanMatik-1.4-Windows.zip` oluşturur. GitHub yayını doğrulanırsa Qt,
PyQt5 ve PyQt5-sip kaynaklarını ZIP'e tekrar eklemez. Yayın doğrulanamazsa
bu arşivleri de pakette tutar.

Windows ZIP'ini yayımlarken indirme bağlantısının yanına şu bağlantıyı da ekleyin:
[ZamanMatik 1.4 için Qt, PyQt5 ve PyQt5-sip kaynak kodları (ücretsiz)](https://github.com/cezateknik/zmnmtk/releases/tag/qt-pyqt5-5.15.2-kaynak).

Yeniden derlemeden önce eski
çıktıyı ayrı bir klasöre taşıyın. Sürüm değişikliğinde bağımlılıkları,
kaynak arşivlerini ve ilgili lisansları birlikte güncelleyin.

29.12.2026 tarihli düzenlemede lisans bildirimleri yenilendi. Kaynaklar ve
değiştirilebilir Qt kitaplıkları Windows paketine eklendi.
