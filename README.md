# twitter-hashtag-collector-notdebtcollector2-

Skrip Python untuk mengumpulkan posting X (Twitter) berdasarkan hashtag dalam rentang waktu luas (bulanan/tahunan), diurutkan dari terlama ke terbaru, dan dipisah antara posting yang **sudah** dan **belum** kamu like.

- Output: `hasil.html` dan `hasil.json` 

## Cara kerja

Skrip membuka browser dengan akun X-mu sendiri (kamu login manual sekali). Lalu skrip mencari hashtag per jendela waktu kecil (default 7 hari) dari tanggal awal sampai akhir, menggabungkan hasilnya, dan mengurutkannya. Untuk status like, skrip membaca halaman Likes-mu dan mencocokkannya dengan hasil pencarian.

## Instalasi

Butuh Python 3.9 atau lebih baru.

```bash
pip install -r requirements.txt
playwright install chromium
```

## Cara pakai

```bash
python collector.py --tag namahashtag --user usernamekamu --start 2023-01-01 --end 2024-01-01
```

| Opsi | Keterangan |
|------|------------|
| `--tag` | Hashtag tanpa tanda `#` |
| `--user` | Username X-mu tanpa `@` |
| `--start` | Tanggal mulai (YYYY-MM-DD) |
| `--end` | Tanggal akhir (YYYY-MM-DD) |
| `--step` | Panjang jendela pencarian dalam hari (default 7) |

Langkah:

1. Jalankan perintah di atas.
2. Browser terbuka. Login ke X, lalu kembali ke terminal dan tekan **Enter**.
3. Tunggu sampai selesai.
4. Buka `hasil.html` di browser untuk melihat hasil. Data mentah ada di `hasil.json`.

## Tips

- Hasil kurang lengkap? Perkecil `--step` (misalnya 2 atau 3).
- Sesi login tersimpan di folder `profil_browser`, jadi tidak perlu login ulang.

## Peringatan

- Mengambil data dengan cara ini melanggar Ketentuan Layanan X. Ada risiko akunmu dibatasi atau ditangguhkan. Gunakan dengan wajar dan atas tanggung jawab sendiri.
- Tampilan X sering berubah, sehingga skrip bisa berhenti bekerja dan perlu diperbarui.
- X membatasi scroll dan halaman Likes, jadi hasil bisa tidak lengkap, terutama untuk like yang sangat lama.
- Jangan bagikan folder `profil_browser` karena berisi sesi loginmu.

## Lisensi

Bebas dipakai dan dimodifikasi.
