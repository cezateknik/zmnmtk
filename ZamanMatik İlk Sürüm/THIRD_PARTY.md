# ZamanMatik 1.4 üçüncü taraf bildirimleri

ZamanMatik uygulama kodunun lisansı GNU GPLv3'tür. Aşağıdaki bileşenlerin
telif hakları kendi sahiplerine aittir. Bu liste Windows paketini kapsar.
GNU GPLv3 metni [LICENSE](LICENSE) dosyasındadır. Diğer lisans metinleri
ve telif bildirimleri paketin `licenses` klasöründedir.
Uygulamada **Seçenekler > Lisans** listesinden de okunabilir.

| Bileşen | Lisans veya bildirim |
| --- | --- |
| CPython 3.12.16 | Python Software Foundation ve Python.txt içindeki diğer koşullar |
| PyQt5 5.15.11 (Riverbank Computing) | GNU GPLv3 |
| Qt 5.15.2 temel kitaplıkları (PyQt5-Qt5) | GNU LGPLv3, Qt içindeki üçüncü taraflar için ayrıca Qt-Third-Party.txt |
| Qt WebGL 5.15.2 platform eklentisi (`qwebgl.dll`) | GNU GPLv3 kapsamında dağıtılır. [Lisans metni](LICENSE) |
| Mesa 12.0.0 ve llvmpipe (`opengl32sw.dll`) | MIT ve sürücü bildirimleri: [Mesa-12.0.0.txt](licenses/Mesa-12.0.0.txt) |
| LLVM 3.6.2 (`opengl32sw.dll`) | University of Illinois/NCSA Open Source License: [LLVM-3.6.2.txt](licenses/LLVM-3.6.2.txt) |
| PyQt5-sip 12.20.2 | BSD-2-Clause |
| Requests 2.34.2 | Apache-2.0 ve paketin NOTICE bildirimi |
| urllib3 2.8.1 | MIT |
| charset-normalizer 3.5.3 | MIT |
| idna 3.22 | BSD-3-Clause |
| certifi 2026.11.20 ve Mozilla sertifika verileri | MPL-2.0 |
| OpenSSL 3.5.10 | Apache-2.0, Copyright The OpenSSL Project Authors |
| libffi ve zlib | İlgili libffi.txt ve zlib-1.4.txt dosyaları |
| PyInstaller 6.22.3 önyükleyicisi | GPLv2 veya sonrası, PyInstaller dağıtım istisnasıyla |
| setuptools 84.2.1 ve alt bileşenleri | MIT ve setuptools bildirim dosyasındaki diğer lisanslar |
| packaging 26.4 | Apache-2.0 veya BSD-2-Clause |

Qt kitaplıkları dinamik olarak yüklenir. LGPLv3 kapsamındaki kitaplıkları
değiştirebilir, yeniden bağlayabilir ve bu değişikliklerde hata ayıklamak
amacıyla tersine mühendislik yapabilirsiniz. Adımlar README.md içindedir.
Qt modüllerinin kendi kaynaklarındaki diğer bildirimler de geçerlidir.

## ZamanMatik 1.4 için kaynak kodları

[GitHub Releases](https://github.com/cezateknik/zmnmtk/releases/tag/qt-pyqt5-5.15.2-kaynak) üzerinden aşağıdaki kaynak arşivlerini ücretsiz indirebilirsiniz:

- [Qt 5.15.2 (tüm modüller, tar.xz)](https://github.com/cezateknik/zmnmtk/releases/download/qt-pyqt5-5.15.2-kaynak/qt-everywhere-src-5.15.2.tar.xz)
- [PyQt5 5.15.11 (tar.gz)](https://github.com/cezateknik/zmnmtk/releases/download/qt-pyqt5-5.15.2-kaynak/PyQt5-5.15.11.tar.gz)
- [PyQt5-sip 12.20.2 (tar.gz)](https://github.com/cezateknik/zmnmtk/releases/download/qt-pyqt5-5.15.2-kaynak/pyqt5_sip-12.20.2.tar.gz)

Windows paketinde ZamanMatik'in kaynak kodu ve derleme talimatları `kaynak`,
diğer paketlenmiş kaynak arşivleri `kaynak/upstream` klasöründedir.
Derlemede kullanılan Qt alt modüllerinin ve Python bağımlılıklarının adresleri
ve SHA-256 değerleri `kaynak/sources.json` dosyasındadır.

## Diğer bilgiler

Bu paket, sistemde varsa
kullanılabilen winshell ve win32com modüllerini içermez. Windows sistem
bileşenleri ve Microsoft çalışma zamanı dosyaları kendi koşullarına tabidir.

- [PyQt lisans bilgisi](https://www.riverbankcomputing.com/software/pyqt/intro/)
- [Qt açık kaynak lisansları](https://www.qt.io/development/open-source-lgpl-obligations)
- [Qt 5.15.2 kaynak arşivi](https://download.qt.io/archive/qt/5.15/5.15.2/submodules/)
- [Qt WebGL 5.15.2 lisans bildirimi](https://github.com/qt/qtwebglplugin/blob/v5.15.2/src/plugins/platforms/webgl/qwebglintegration.cpp)
- [Mesa 12.0.0 kaynak arşivi](https://archive.mesa3d.org/older-versions/12.x/12.0.0/)
- [LLVM 3.6.2 lisansı](https://releases.llvm.org/3.6.2/LICENSE.TXT)
- [Python lisansları](https://docs.python.org/3.12/license.html)
- [OpenSSL 3.5.10 lisansı](https://github.com/openssl/openssl/blob/openssl-3.5.10/LICENSE.txt)
- [Mozilla Public License 2.0](https://www.mozilla.org/MPL/2.0/)
