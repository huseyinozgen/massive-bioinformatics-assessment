# 1) İhtiyaç Analizi ve Hizmet Paketi Önerisi

## Neden klasik testler “temiz” çıkıp yine de bozulma görülebilir?
- **Kültürlenemeyen / düşük bolluklu** mikroorganizmalar (plak yöntemleri kaçırabilir).
- **Starter kültür dengesinin bozulması** (tat/kokuya etkisi yüksek, yakalaması zor).
- **Bakteriyofaj (starter virüsü) etkisi**: Fermentasyon performansı düşebilir, yan ürünler artabilir.
- **Çapraz kontaminasyon** (CIP, hat, ambalaj, su, hava) ve parti bazlı dalgalanmalar.
- **Metabolit/toksin üreten fırsatçı türler** (genetik iz, fenotipik testlerden önce yakalanabilir).

## Önerilen ana paket (Kriz + Önleyici Aksiyon Paketi)
**A. Shotgun Metagenomik Dizileme (Oxford Nanopore) + Shotgun Metagenomik Analiz**  
Numune seti: ham süt, proses öncesi yoğurt, ambalajlı ürün (tercihen her biri için ≥3 tekrar + farklı şehir/parti).

**B. AMR ve İkincil Metabolit Gen Analizi**  
Antimikrobiyal direnç genleri + toksin/bozulma ile ilişkili metabolit gen kümeleri.

**C. Viral Metagenomik (opsiyonel ama güçlü öneri)**  
Starter kültürleri etkileyen **bakteriyofajlar** ve olası viral kontaminasyonlar.

**D. Prokaryotik Tüm Genom Dizileme + Prokaryotik AMR (faz-2, doğrulama/iz sürme)**  
Metagenomik çıktılarda şüpheli bulunan türler için izolasyon yapılabilirse, WGS ile suş düzeyi ayrım ve kaynak izleme.

## Neden bu hizmetleri seçtik?
- **Shotgun metagenomik**: kültür bağımsız “ne var?” yanıtı; komünite + fonksiyon görünür.
- **Metagenomik analiz**: aşama bazlı karşılaştırma (ham süt → proses → paketli) ile bozulmanın “nerede” başladığını gösterir.
- **AMR/sekonder metabolit**: risk genleri ve bozulma mekanizmasına dair erken sinyal.
- **Viral metagenomik**: yoğurt üretiminde **faj** gibi “görünmez” etkileri yakalamak için kritik.
- **WGS (izolat)**: kararların sahada uygulanması için suş düzeyinde netlik (iz sürme).

# 2) Süreci Sade Dille (Uçtan uca)

1. **Numune planı & kabul kriterleri**: parti/şehir seçimi, soğuk zincir, kodlama.
2. **Örnek hazırlama & DNA izolasyonu**: yoğurt matriksine uygun protokol.
3. **Dizileme (Nanopore)**: her örnek için ham okuma (FASTQ) üretimi.
4. **Biyoenformatik analiz**: QC → taksonomi → fonksiyon/anotasyon → örnekler arası karşılaştırma.
5. **AMR & metabolit/toksin gen taraması**: riskli genlerin örnek bazlı raporu.
6. **Raporlama & aksiyon planı**: kontaminasyon noktaları + önleyici öneriler.
7. **(Opsiyonel) İzolat WGS**: şüpheli suş doğrulama ve kaynak izleme.

# 3) Firma Açısından Faydalar
- Krizin kök nedenini **veriyle** ortaya koyma (aşama/parti/şehir bazlı).
- QC süreçlerinde **erken uyarı** parametreleri belirleme.
- CIP/hat/ambalaj kaynaklı kontaminasyonu **lokalize etme**.
- AMR ve risk genleri ile **regülasyon ve itibar** riskini azaltma.
- Geri çağırma maliyetlerini azaltma; **marka güveni** artışı.

# 4) İletişim ve Teknik Destek Planı (Özet)
- **Gün 0-1:** Kick-off + numune planı + lojistik yönerge
- **Gün 2-5:** Numune kabul + izolasyon + hazırlık
- **Gün 6-10:** Dizileme
- **Gün 11-15:** Analiz + ara bulgu toplantısı
- **Gün 16-20:** Final rapor + yönetici özeti + aksiyon önerileri  
Destek: tek teknik sorumlu, haftalık durum e-postası, acil durumda 24 saat içinde dönüş.

# 5) E-posta Taslağı (≤ 250 kelime)

Konu: Yoğurt Bozulma Krizi için Metagenomik Kök Neden Analizi Önerimiz

Sayın [İsim Soyisim],

Raflardan toplatılan yoğurt partilerinde klasik mikrobiyolojik testlerin standartlara uygun çıkmasına rağmen tat/koku bozulmasının devam etmesi, kültürlenemeyen ya da düşük bolluklu mikroorganizmalar ile starter dengesini etkileyen “görünmez” etkenleri (ör. bakteriyofajlar) düşündürmektedir.

Bu nedenle, ham süt–proses öncesi–ambalajlı ürün zincirinden alınan numuneler için Oxford Nanopore tabanlı **shotgun metagenomik dizileme** ve kapsamlı **metagenomik analiz** öneriyoruz. Bu yaklaşım, örneklerdeki mikrobiyal kompozisyonu kültür bağımsız biçimde ortaya koyar; hangi üretim aşamasında dengenin bozulduğunu ve olası kontaminasyon kaynaklarını gösterebilir. Ek olarak, **AMR ve toksin/sekonder metabolit gen taraması** ile potansiyel risk genleri raporlanacaktır. Starter performansını etkileyebilecek ajanları dışlamak için **viral metagenomik** modülünü de opsiyonel olarak pakete ekliyoruz.

Çalışma sonunda; (i) aşama bazlı kök neden değerlendirmesi, (ii) riskli tür/gen listesi, (iii) önleyici kalite kontrol önerileri ve (iv) istenirse şüpheli izolatlarda WGS ile doğrulama/iz sürme çıktıları paylaşacağız.

Uygun görürseniz bugün/yarın kısa bir görüşme ile numune planını netleştirip proformayı iletebilirim.

Saygılarımla,  
[Ad Soyad]  
Massive Bioinformatics | Satış

# 6) Proforma (Örnek)

Aşağıdaki teklif, **öngörülen** numune adedi üzerinden hazırlanmıştır (KDV hariç).

- Numune seti: ham süt (3), proses öncesi (3), ambalajlı ürün (3) → **Toplam 9 numune**
- Teslimat: Final rapor 20 iş günü (opsiyonel hızlı teslim ayrı fiyatlanır)

| Kalem | Hizmet | Adet | Birim (TL) | Tutar (TL) |
|---|---|---:|---:|---:|
| 1 | Shotgun Metagenomik Dizileme (Nanopore) | 9 | 18.000 | 162.000 |
| 2 | Shotgun Metagenomik Analiz (QC, anotasyon, çeşitlilik, karşılaştırma) | 9 | 8.000 | 72.000 |
| 3 | AMR + Sekonder Metabolit/Toksin Gen Analizi | 9 | 4.500 | 40.500 |
| 4 | Viral Metagenomik Analiz (opsiyonel) | 9 | 6.000 | 54.000 |
| 5 | Proje Yönetimi, Raporlama, Yönetici Özeti & Aksiyon Workshop (1 oturum) | 1 | 25.000 | 25.000 |

**Ara Toplam (opsiyonel viral hariç): 299.500 TL**  
**Ara Toplam (viral dahil): 353.500 TL**  
KDV: %20 (uygulanır)  
Ödeme: %50 başlangıç / %50 teslim  
Geçerlilik: 15 gün

Opsiyonel Faz-2 (izolat WGS, şüpheli tür başına):  
- Prokaryotik Tüm Genom Dizileme + AMR: **numune başı 12.000 TL** (izolat temin edilirse)
