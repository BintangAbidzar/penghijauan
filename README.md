# Penghijauan GitHub

Tiga program mandiri menampilkan catatan harian yang sama dalam C (`main.c`), C++ (`main.cpp`), dan Rust (`main.rs`). Setiap commit otomatis memperbarui tanggal, jumlah, dan target di ketiga program. Sebelum push, GitHub Actions mengompilasi semuanya dan mencocokkan keluaran setiap program dengan `tanggal.txt`.

GitHub Actions berjalan setiap hari sekitar pukul **09.17 WIB**. Untuk setiap tanggal baru, workflow memilih target 1–6 atau 8 commit secara acak. Target 1–3 lebih sering terpilih. Setiap commit mencatat nomor urut dan target hari itu di `tanggal.txt`.

Workflow juga berjalan ketika file workflow diperbarui di `main`. Untuk menjalankannya secara manual, buka **Actions → Catatan harian → Run workflow**. Menjalankan ulang pada hari yang sama melewati nomor yang sudah tercatat.

Commit otomatis memakai alamat noreply pemilik repo. Jika GitHub belum mengaitkan commit dengan profil Anda, salin alamat noreply dari [pengaturan email GitHub](https://github.com/settings/emails) ke variabel repositori `COMMIT_EMAIL` melalui **Settings → Secrets and variables → Actions → Variables**. Perubahan ini berlaku untuk commit berikutnya.

Jika push otomatis gagal, periksa izin tulis GitHub Actions dan aturan branch utama. Grafik kontribusi dapat memerlukan waktu hingga 24 jam untuk diperbarui. [Panduan GitHub](https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/troubleshooting-missing-contributions)

## Memeriksa hasil hari ini

Buka [riwayat Catatan harian](https://github.com/BintangAbidzar/penghijauan/actions/workflows/harian.yml), pilih eksekusi terbaru, lalu buka job **catat**. Langkah **Simpan tanggal hari ini** menampilkan commit yang dibuat. Cocokkan hasilnya dengan [tanggal terakhir di branch utama](https://github.com/BintangAbidzar/penghijauan/blob/main/tanggal.txt).
