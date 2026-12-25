# Credit Scoring: Memprediksi Gagal Bayar Pinjaman Online

[Read in English](README.en.md)

Proyek data science dari data mentah sampai keputusan bisnis: pemohon mana yang aman disetujui, di skor berapa batasnya, dan alasan apa yang bisa diberikan kepada pemohon yang ditolak.

| Hasil di 50.000 pinjaman tahun 2015, yang tidak dipakai melatih model | |
|---|---|
| Model | Scorecard 14 fitur (WOE + regresi logistik), Gini 0,335. Skor kredit FICO saja 0,204 |
| Aturan keputusan | Setujui skor 526 ke atas, setara peluang gagal bayar paling tinggi 21,8% |
| Risiko | Dengan menolak 13% pemohon, gagal bayar turun dari 14,6% ke 12,6% dan pokok yang hilang turun 24% |
| Keuntungan | Laba naik 19%, dengan asumsi biaya dana dan operasional 5% dari pokok |

![Sebaran skor dan gagal bayar per rentang skor](hasil/05_skor_dan_gagal_bayar.png)

![Pemantauan model per kuartal](hasil/06_pemantauan.png)

## Temuan dan keputusan penting

- **Data dibagi menurut waktu, bukan diacak.** Model belajar dari pinjaman 2013–2014 dan diuji di pinjaman 2015, seperti pemakaian sebenarnya.
- **Kolom yang membocorkan jawaban disingkirkan.** Satu kolom saja (`last_fico_range_low`) memberi AUC 0,91, karena baru terisi setelah peminjam menunggak.
- **Batas skor dihitung dari uang yang benar-benar masuk dan hilang.** Satu pinjaman macet menghapus keuntungan dari 3,6 pinjaman lancar.
- **Pemantauan standar ternyata tidak cukup.** Profil pemohon hampir tidak berubah (PSI tiap kuartal paling tinggi 0,018), tetapi gagal bayar di 2015 naik, sehingga kerugian diremehkan 14%.
- **Grade LendingClub masih menyisakan risiko yang belum dihargai.** Di grade C bunganya sama-sama sekitar 13%, tetapi gagal bayarnya 23% untuk skor terendah dan 15% untuk skor tertinggi.
- **Model yang lebih rumit diuji, lalu tidak dipilih.** Gradient boosting menambah laba sekitar 5%, tetapi keputusannya sulit dijelaskan kepada pemohon.

## Isi folder

| File | Isi |
|---|---|
| `credit_scoring.ipynb` | Notebook utama, lengkap dengan output, jadi bisa dibaca tanpa dijalankan |
| `hasil/scorecard.xlsx` | Modelnya, dalam bentuk tabel poin yang bisa dipakai tanpa Python |
| `hasil/` | 8 grafik dan ringkasan angka |
| `siapkan_data.py` | Mengambil sampel 150.000 pinjaman dari data mentah LendingClub ke folder `data/` |

**Teknik:** pandas, analisis vintage, pembagian data *out-of-time*, WOE dan IV, pengelompokan monoton, regresi logistik, penskalaan poin, Gini dan KS, interval kepercayaan bootstrap, gradient boosting sebagai pembanding, PSI, *expected loss* (PD × EAD × LGD), dan analisis titik impas.

## Cara menjalankan

Semua library yang dipakai sudah ada di Anaconda, jadi tidak ada yang perlu dipasang.

1. Buka **Anaconda Prompt** dari Start Menu, lalu masuk ke folder proyek:
   ```
   cd "lokasi\folder\credit-scoring"
   ```
2. Kalau folder `data/` belum ada, buat dulu sampelnya. Cukup sekali, perintah ini membaca 392 MB dari internet:
   ```
   python siapkan_data.py
   ```
   Folder itu tidak ikut diunggah ke GitHub karena lisensi datanya belum jelas.
3. Buka notebook dengan `jupyter notebook credit_scoring.ipynb`, lalu pilih menu **Run > Run All Cells**. Di komputer 4 inti selesai dalam sekitar setengah menit, di laptop bisa beberapa menit.

Dengan **VS Code**: File > Open Folder, buka `credit_scoring.ipynb`, klik **Select Kernel** di kanan atas, pilih **Python Environments**, lalu `base`, kemudian **Run All**.

Tanpa Anaconda: `pip install -r requirements.txt`. Di versi scikit-learn yang berbeda, angka gradient boosting bisa bergeser sedikit, sedangkan angka scorecard tetap sama.

## Menghitung skor dengan Excel

Buka `hasil/scorecard.xlsx`. Mulai dari **570 poin**, lalu tambahkan poin tiap fitur sesuai kelompok pemohon. Skor 526 ke atas disetujui. Untuk fitur angka, batas atas termasuk ke dalam kelompoknya: FICO 688 masuk kelompok `672 – 688`.

## Keterbatasan

Data hanya memuat pemohon yang **sudah disetujui** LendingClub, jadi perilaku orang yang ditolak tidak diketahui. Datanya dari Amerika Serikat, sehingga poinnya tidak bisa langsung dipakai di Indonesia. Biaya 5% adalah asumsi, dan keadilan antar kelompok orang belum bisa diuji karena datanya tidak ada. Rinciannya di bagian 13 notebook, termasuk cara menyesuaikannya untuk Indonesia.

## Sumber data

LendingClub, pinjaman yang disetujui 2007 sampai 2018, dari [salinan publik H2O.ai](https://h2o-public-test-data.s3.amazonaws.com/bigdata/laptop/lending-club/accepted_2007_to_2018Q4.csv.gz) (392 MB). Data yang sama tersedia di [Kaggle](https://www.kaggle.com/datasets/wordsforthewise/lending-club). Dipakai di sini untuk belajar, bukan untuk tujuan komersial.
