# Penghijauan GitHub

GitHub Actions memperbarui `tanggal.txt` di branch utama setiap hari sekitar pukul **09.17 WIB**. Menjalankan workflow lagi pada tanggal yang sama akan melewati commit jika tanggal sudah tercatat.

## Aktivasi

1. Buat repositori kosong di akun GitHub pribadi Anda. Gunakan repositori milik sendiri agar commit memenuhi syarat grafik kontribusi.
2. Dari folder proyek, jalankan perintah berikut setelah mengganti `USERNAME` dan `NAMA-REPO`.

   ```powershell
   git remote add origin https://github.com/USERNAME/NAMA-REPO.git
   git push -u origin main
   ```

3. Periksa alamat noreply Anda di [pengaturan email GitHub](https://github.com/settings/emails). Workflow memakai format `ID+USERNAME@users.noreply.github.com` milik pemilik repositori. Jika alamat Anda berbeda, isi variabel repositori `COMMIT_EMAIL` melalui **Settings → Secrets and variables → Actions → Variables** dengan alamat yang terhubung ke akun Anda. Alamat ini akan terlihat pada commit.
4. Buka **Actions → Catatan harian → Run workflow** untuk menguji. Setelah berhasil, periksa commit dan isi `tanggal.txt` di branch utama. Jadwal selanjutnya berjalan di GitHub meskipun komputer mati.

Jika push dari workflow ditolak, periksa izin tulis GitHub Actions dan aturan branch utama. Untuk repositori privat, aktifkan **Private contributions** di pengaturan grafik profil jika ingin kontribusi terlihat oleh orang lain. Grafik dapat memerlukan waktu hingga 24 jam untuk diperbarui. [Panduan kontribusi GitHub](https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/troubleshooting-missing-contributions)
