import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Dosyayı doğrudan sarı klasörün içinden okuyoruz
df = pd.read_csv("zaman_serisi_odev/EREGL Geçmiş Verileri.csv")

# 2. SÜTUN ADLARINDAKİ TIRNAK VE NOKTALARI TEMİZLEME
# Başlıkları tırnaklardan arındırıp, "Hac." sütununu düzgün "Hac" haline getiriyoruz
df.columns = df.columns.str.replace('"', '').str.replace("'", "").str.strip()
df.rename(columns={'Hac.': 'Hac'}, inplace=True)

# 3. Fiyat sütununu sayıya çevirme
df['Şimdi'] = df['Şimdi'].astype(str).str.replace('.', '', regex=False).str.replace(',', '.', regex=False)
df['Şimdi'] = pd.to_numeric(df['Şimdi'], errors='coerce')

# 4. Hacim sütununu sayıya çeviren fonksiyon
def hacim_temizle(val):
    if pd.isna(val): return np.nan
    val = str(val).replace('"', '').replace("'", "").replace(',', '.').strip()
    if 'M' in val: return float(val.replace('M', '')) * 1_000_000
    if 'K' in val: return float(val.replace('K', '')) * 1_000
    return float(val)

df['Hacim_Sayisal'] = df['Hac'].apply(hacim_temizle)

# 5. Tarih ayarları ve sıralama
df['Tarih'] = pd.to_datetime(df['Tarih'], format='%d.%m.%Y')
df.set_index('Tarih', inplace=True)
df.sort_index(inplace=True)

# =========================================================
# 4. ÖRNEK İSTATİSTİKLER (Konsola Yazdırılacak)
# =========================================================
print("\n========== EREĞLİ HİSSESİ ÖRNEK İSTATİSTİKLERİ ==========")
print(f"Ortalama Kapanış Fiyatı : {df['Şimdi'].mean():.2f} TL")
print(f"Medyan Kapanış Fiyatı   : {df['Şimdi'].median():.2f} TL")
print(f"Standart Sapma (Volatilite): {df['Şimdi'].std():.2f} TL")
print(f"Minimum Değer (En Düşük)  : {df['Şimdi'].min():.2f} TL")
print(f"Maksimum Değer (En Yüksek): {df['Şimdi'].max():.2f} TL")
print("=========================================================\n")

# =========================================================
# 5. GÖRSELLEŞTİRME (İstenen Tüm Grafiklerin Sırayla Çizimi)
# =========================================================

# Hareketli Ortalamalar (30 ve 90 Günlük)
df['MA30'] = df['Şimdi'].rolling(window=30).mean()
df['MA90'] = df['Şimdi'].rolling(window=90).mean()

# GRAFİK 1: Kapanış Fiyatı ve Hareketli Ortalamalar
plt.figure(figsize=(11, 5))
plt.plot(df.index, df['Şimdi'], color='royalblue', alpha=0.5, label='Kapanış Fiyatı')
plt.plot(df.index, df['MA30'], color='orange', linewidth=2, label='30 Günlük Hareketli Ortalama')
plt.plot(df.index, df['MA90'], color='crimson', linewidth=2, label='90 Günlük Hareketli Ortalama')
plt.title('EREGL Kapanış Fiyatı ve Hareketli Ortalamalar (30 & 90 Gün)', fontsize=12, fontweight='bold')
plt.xlabel('Tarih')
plt.ylabel('Fiyat (TL)')
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

# GRAFİK 2: Hacim Grafiği
plt.figure(figsize=(11, 4))
plt.bar(df.index, df['Hacim_Sayisal'], color='darkgrey', alpha=0.8, label='İşlem Hacmi')
plt.axhline(df['Hacim_Sayisal'].mean(), color='red', linestyle='--', label='Ortalama Hacim')
plt.title('EREGL Günlük İşlem Hacmi Grafiği', fontsize=12, fontweight='bold')
plt.xlabel('Tarih')
plt.ylabel('Hacim (Lot)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# GRAFİK 3: Dağılım Grafikleri (Histogram ve Boxplot Yan Yana)
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Histogram
sns.histplot(df['Şimdi'], bins=50, kde=True, color='purple', ax=axes[0])
axes[0].set_title('EREGL Fiyat Dağılımı (Histogram)', fontsize=11, fontweight='bold')
axes[0].set_xlabel('Fiyat (TL)')
axes[0].set_ylabel('Frekans')

# Boxplot
sns.boxplot(y=df['Şimdi'], color='cyan', ax=axes[1])
axes[1].set_title('EREGL Fiyat Aykırı Değer Analizi (Boxplot)', fontsize=11, fontweight='bold')
axes[1].set_ylabel('Fiyat (TL)')

plt.suptitle('Fiyat Dağılım ve Yayılım Analizleri', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.show()