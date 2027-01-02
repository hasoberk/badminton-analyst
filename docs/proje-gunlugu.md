# Proje Günlüğü

Her günün sonunda güncellenir. Dört soruya cevap verir: ne kullandık, görevi neydi,
neden onu seçtik, hangi sorunu nasıl çözdük?

## 1. Kararlar: ne, neden, başka ne olabilirdi?

| Gün | Seçim | Görevi | Neden seçildi? | Alternatif |
|---|---|---|---|---|
| 1 | Parçalı sistem | Top, oyuncu, vuruş ve raporu ayrı adımlarda çözer | Her parça ayrı ölçülür ve değiştirilir, hatanın yeri bulunur. Dezavantajı: hatalar birikir | Videodan doğrudan rapor üreten tek model; çok fazla etiketli maç ister |
| 1 | Sanal ortam (venv) | Projenin paketlerini diğer projelerden ayırır | Sürüm çakışmasını önler | Docker (daha ağır), Conda |
| 1 | Python 3.13 | Kodu çalıştırır | Derlenmiş paketler en yeni sürüme (3.14) geç gelebilir | Python 3.14 |
| 1 | Sabit sürümler (`==`) | Aynı kurulumu tekrarlanabilir yapar | Yeni bir sürüm kodu sessizce bozamaz | `uv.lock` ile dolaylı paketleri de kilitlemek |
| 1 | `.gitignore` | Video, ağırlık ve `.env` dosyalarını Git dışında tutar | Büyük dosyalar, belirsiz video lisansı, gizli anahtarlar | Git LFS (lisans sorununu çözmez) |
| 1 | `Test/match1` rallisi | Modelin sınanacağı video | TrackNetV3 eğitimde görmedi, veri sızıntısı olmaz | Kendi videomuzu elle etiketlemek |
| 2 | OpenCV | Videoyu okur, kareye çizim yapar | Okuma ve çizim tek pakette | PyAV, FFmpeg |
| 2 | Generator (`yield`) | Kareleri tek tek verir | Bellek sabit kalır: 2,76 MB. Liste bu rallide 1,43 GB, 2 saatlik maçta yaklaşık 597 GB isterdi | Kareleri PNG olarak diske yazmak |
| 2 | `try/finally` | Video dosyasını her durumda kapatır | Okuma yarıda kesilse de dosya açık kalmaz | `with` destekleyen bir sınıf |
| 3 | TrackNetV3 (hazır model) | Her karede topun yerini bulur | Birkaç kareye birlikte baktığı için bulanık topu hareketinden tanır. Yazarların test sonucu: F1 %98,56 | YOLOv7 (aynı testte F1 %68,00), TrackNetV2 (%97,03), sıfırdan eğitim |
| 3 | Google Colab | GPU sağlar | Ücretsiz GPU ile başlamaya yeter | Kendi bilgisayarında CPU (yavaş), ücretli bulut GPU |
| 3 | Sabit commit (`6eda442`) | Başkasının kodunun hep aynı sürümünü kullanır | Repo güncellenince notebook bozulmaz | Her seferinde en son sürüm |
| 3 | `weights_only=True` | Ağırlık dosyasını güvenli açar | `.pt` dosyası pickle içerir, açılırken kod çalıştırabilir. Bu ayar yalnızca veriyi okur | `False`; yalnızca güvenilen dosyada |

## 2. Sorunlar ve çözümler

### S1. pip kurulumu çöktü (Gün 1)
- **Belirti:** `No module named 'pip._vendor.packaging'`
- **Sebep:** Windows'un 260 karakterlik yol sınırı. Proje yolu çok uzundu, pip'in 27 dosyası sınırı aşıyordu.
- **Nasıl bulundu:** Dosyaların tam yol uzunluğu hesaplandı.
- **Çözüm:** Sanal ortam kısa bir yola kuruldu: `C:\Users\Hasan Berk\.venvs\badminton-analyst`
- **Ders:** Hata mesajı eksik dosyayı gösterir, asıl sebebi değil.

### S2. GitHub kimlik hatası (Gün 1)
- **Belirti:** `Password authentication is not supported`
- **Sebep:** Git, geçerli GitHub oturumu yerine eski bir kayıtlı bilgiyi kullanıyordu.
- **Çözüm:** Yalnızca bu repoda Git, GitHub CLI (`gh`) oturumuna bağlandı.
- **Ders:** Genel ayarı değiştirmek yerine etkisi en dar çözümü seç.

### S3. CSV'deki sıfırlar (Gün 1)
- **Belirti:** 28 karede konum `(0,0)`, 3 karede ise top görünür ama `Y=0`.
- **Sebep:** `(0,0)` "top görünmüyor" demek. `Y=0` olan 3 karede top gerçekten kadrajın üst kenarında.
- **Çözüm:** 0 olanları silmek yerine `Visibility` sütununa bakılacak.
- **Ders:** Bir değeri hatalı saymadan önce videodan kontrol et.

### S4. Taşınan projede Git yoktu (Gün 2)
- **Belirti:** Proje klasörü taşınınca `.git` klasörü gelmedi.
- **Çözüm:** Kod GitHub'da olduğu için geçmiş ve bağlantı oradan geri kuruldu.
- **Ders:** Düzenli push yedek görevi görür.

### S5. TrackNetV3'ün gereksinim listesi eksik ve eski (Gün 3)
- **Belirti:** `requirements.txt` PyTorch 1.10 istiyor, gerekli olan `pycocotools` ise listede yok.
- **Nasıl bulundu:** `predict.py` içindeki import'lar izlendi: `predict.py` -> `test.py` -> `pycocotools`.
- **Çözüm:** Eski sürümler kurulmadı, yalnızca eksik paketler kuruluyor. Kod PyTorch 2.16 ve NumPy 2.6 ile, rastgele ağırlıklarla 20 karelik klipte denendi ve çökmeden bitti.
- **Ders:** Gereksinim listesine güvenmeden önce kodun neyi import ettiğine bak.

### S6. Test etiketinde bir hata (Gün 3)
- **Belirti:** TrackNetV3 yazarları test etiketlerinin düzeltilmiş halini yayımlamış.
- **Bulgu:** Bizim rallide tek fark 322. kare: asıl CSV'de top görünmüyor, düzeltilmişte görünüyor.
- **Karar:** 5. gündeki ölçümde düzeltilmiş etiket kullanılacak.
- **Ders:** Cevap anahtarı da hatalı olabilir.

### S7. Bozuk video "bulunamadı" hatası veriyordu (Gün 1-3 incelemesi)
- **Belirti:** Yarım inmiş bir video `FileNotFoundError` veriyordu, oysa dosya yerindeydi.
- **Nasıl bulundu:** Kod bozuk dosya, klasör ve yarım videoyla denendi.
- **Çözüm:** İki durum ayrıldı: dosya yoksa `FileNotFoundError`, dosya bozuksa `ValueError`.
- **Ders:** Hata mesajı, kullanıcıyı doğru sebebe götürmeli.

## 3. Ölçümler

| Gün | Ne ölçüldü? | Sonuç |
|---|---|---|
| 1 | CSV satırı / video karesi | 517 / 517 |
| 1 | Topun görünmediği kare (asıl CSV) | 28 / 517 (%5,4) |
| 2 | Video | 1280x720, 30 fps, 17,2 saniye |
| 3 | Video okuma hızı | yaklaşık 650 kare/saniye (517 kare 0,8 saniye) |
| 3 | Video okurken RAM artışı | 54 MB |
| 3 | Video okurken CPU | 12 çekirdekten ortalama 1,7'si |
| 3 | TrackNetV3'ün veri hazırlığı | 517 kare için yaklaşık 4,4 GB RAM (130 karelik ölçümden hesaplandı) |

## 4. Mülakat soruları

**`yield` programı hızlandırır mı?**
Hayır. Aynı sayıda kare okunur. Kareler tek tek tutulduğu için bellek kullanımı sabit kalır.

**Neden `frame[y, x]`?**
Görüntü bir matristir: önce satır (y), sonra sütun (x). OpenCV'nin çizim fonksiyonları ise `(x, y)` ister.

**Üstverideki kare sayısına neden güvenmedin?**
Başlık bilgisi tahmini veya hatalı olabilir. Etiketler karelerle birebir eşleşmeli, bu yüzden kareler sayıldı.

**API anahtarını yanlışlıkla commit'lersen?**
Önce anahtarı iptal edip yenisini alırım. Dosyayı silmek yetmez, anahtar Git geçmişinde kalır.

**Top takibi için neden YOLO gibi tek kareye bakan bir model kullanmadın?**
Top küçük ve hızlı, tek karede çizgi gibi bulanık görünebilir. TrackNetV3 ardışık karelere ve
arka plan görüntüsüne birlikte bakar, hareketi ipucu olarak kullanır.

**Neden modeli kendin eğitmedin?**
Çok etiketli veri gerekir ve iyi bir açık model var. Emeğimi kendi katkım olan vuruş türü modeline ayırdım.

**TrackNet neden 8 kareye birlikte bakıyor?**
Tek karede top küçük ve bulanıktır, beyaz çizgi veya reklam yazısıyla karışabilir. Ardışık karelerde
ise top düzenli bir yol izler, çizgi yerinde durur. Model topu görüntüsünden ve hareketinden birlikte tanır.

**Arka plan için neden ortalama değil medyan?**
Bir pikselden oyuncu geçince ortalama bozulur, medyan bozulmaz. Örnek: 100, 100, 20, 100, 20, 100, 100
değerlerinin ortalaması 77, medyanı 100'dür; gerçek zemin 100'dür. Sınırı: bir nesne karelerin yarısından
fazlasında aynı yerde durursa arka plan sanılır.

**Başkasının kodunu neden belli bir commit'e sabitledin?**
Repo sahibi kodu değiştirirse notebook bozulabilir veya sonuçlar değişebilir. Sabit commit ile aynı kod
her zaman aynı şekilde çalışır. Dezavantajı: yeni düzeltmeler kendiliğinden gelmez, bilerek güncellenir.
