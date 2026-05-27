# EREGL-Zaman-Serisi-Analizi
# EREGL Hisse Senedi Zaman Serisi Analizi (2016-2026)

Bu proje, Ereğli Demir Çelik (EREGL) hisse senedinin son 10 yıllık (2016-2026) geçmiş verilerini kullanarak trend, volatilite, dağılım ve anomali analizlerini gerçekleştiren bir Python veri analizi çalışmasıdır.

## 🛠️ Kullanılan Teknolojiler
* **Python 3.x**
* **Pandas & NumPy:** Veri temizleme, manipülasyonu ve tiplerin dönüştürülmesi.
* **Matplotlib & Seaborn:** Veri görselleştirme, zaman serisi grafikleri, histogram ve boxplot çizimleri.

## 📊 Yapılan Analizler ve Çıktılar
1. **Temel İstatistikler:** Veri setinin `head()`, `info()` ve `describe()` özetleri çıkartılarak eksik veri kontrolü yapılmıştır.
2. **Örnek İstatistikler:** Ortalama, medyan, standart sapma (volatilite), minimum ve maksimum fiyat değerleri hesaplanmıştır.
3. **Zaman Serisi & Hareketli Ortalamalar:** Kapanış fiyatları, kısa vadeli (30 günlük) ve uzun vadeli (90 günlük) hareketli ortalamalar (MA) ile grafikleştirilmiştir.
4. **İşlem Hacmi Analizi:** Günlük işlem hacimleri bar grafiğiyle gösterilmiş ve ortalama hacim çizgisi eklenmiştir.
5. **Dağılım Analizleri:** Fiyat dağılımının frekansını görmek için **Histogram**, aykırı değer ve anomali tespiti için **Boxplot** grafikleri yan yana sunulmuştur.

## 🚀 Projeyi Çalıştırma
Projeyi bilgisayarınızda çalıştırmak için gerekli kütüphaneleri yükleyip `main.py` dosyasını çalıştırmanız yeterlidir:

```bash
pip install pandas numpy matplotlib seaborn
python main.py
