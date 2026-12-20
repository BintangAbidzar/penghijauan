# Penghijauan GitHub

GitHub Actions membuat lima commit di branch utama setiap hari sekitar pukul **09.17 WIB**. Setiap commit menambahkan satu baris ke `tanggal.txt`. File ini menampilkan catatan untuk tanggal terakhir dalam zona waktu Jakarta.

Workflow juga berjalan ketika file workflow diperbarui di `main`. Untuk menjalankannya secara manual, buka **Actions → Catatan harian → Run workflow**. Menjalankan ulang pada hari yang sama melewati nomor yang sudah tercatat.

Commit otomatis memakai alamat noreply pemilik repo. Jika GitHub belum mengaitkan commit dengan profil Anda, salin alamat noreply dari [pengaturan email GitHub](https://github.com/settings/emails) ke variabel repositori `COMMIT_EMAIL` melalui **Settings → Secrets and variables → Actions → Variables**. Perubahan ini berlaku untuk commit berikutnya.

Jika push otomatis gagal, periksa izin tulis GitHub Actions dan aturan branch utama. Grafik kontribusi dapat memerlukan waktu hingga 24 jam untuk diperbarui. [Panduan GitHub](https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/troubleshooting-missing-contributions)
