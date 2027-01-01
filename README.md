# Daily Algorithm Benchmark

[![Daily Algorithm Benchmark](https://github.com/BintangAbidzar/penghijauan/actions/workflows/harian.yml/badge.svg)](https://github.com/BintangAbidzar/penghijauan/actions/workflows/harian.yml)

Seberapa cepat C, C++ dan Rust mengurutkan 50.000 bilangan dan menjawab 50.000 pencarian? Setiap hari, GitHub Actions menjalankan ketiga program dengan masukan yang sama. Waktu lebih rendah berarti eksekusi lebih cepat pada mesin uji tersebut.

<!-- report -->
### 2027-01-02 · Median dalam milidetik

| Algoritma | C | C++ | Rust |
|:---|---:|---:|---:|
| Quick Sort | 3.927 | 3.904 | 3.984 |
| Merge Sort | 4.850 | 4.122 | 5.067 |
| Binary Search | 4.808 | 4.550 | 1.247 |

![Tren waktu eksekusi hingga 30 hari pengukuran](trend.svg)

[Unduh riwayat lengkap](history.csv)
<!-- /report -->

## Cara membaca hasil

Setiap titik mewakili satu hari pengukuran. Garis menghubungkan maksimal 30 hari pengukuran terakhir. Setiap panel memiliki skala sendiri. Perbedaan perangkat keras runner, compiler, dan beban mesin dapat memengaruhi hasil. Bandingkan tren beberapa hari sebelum menarik kesimpulan.

| Algoritma | Pekerjaan yang diukur |
|:---|:---|
| Quick Sort | Mengurutkan salinan data dengan pivot tengah dan partisi dua arah. |
| Merge Sort | Mengurutkan salinan lain dengan buffer yang dialokasikan sebelum pengukuran. |
| Binary Search | Mencari indeks pertama dengan nilai lebih besar atau sama dengan kunci pada data terurut. Hasilnya panjang data jika semua nilai lebih kecil. |

## Metode

- [C11](main.c) mengelola memori secara manual. [C++17](main.cpp) menggunakan vector, merge dan lower_bound dari STL. [Rust 2021](main.rs) menggunakan slice dan partition_point.
- [Pengendali Python](.github/benchmark.py) membuat data dengan seed 42. Bilangan berada di rentang −50.000 sampai 49.999 dan kunci di rentang −60.000 sampai 59.999.
- Setiap program menjalani satu putaran awal lalu tujuh putaran terukur, masing-masing dalam proses baru. Urutan bahasa dirotasi. Tabel menampilkan median setiap algoritma. Pembacaan input, penyalinan awal, pencetakan dan validasi berada di luar interval pengukuran.
- Setiap hasil dibandingkan dengan referensi Python sorted dan bisect_left. Kasus uji mencakup data kosong, satu elemen, duplikat, urutan naik dan turun, serta batas bilangan bulat 32 bit. Kegagalan menghentikan publikasi.

## Jalankan di Linux

Gunakan GCC, G++, rustc dan Python 3.10 atau lebih baru dari direktori utama proyek.

```sh
gcc -std=c11 -O3 main.c -o bench-c
g++ -std=c++17 -O3 main.cpp -o bench-cpp
rustc --edition=2021 -C opt-level=3 main.rs -o bench-rust
python3 .github/benchmark.py
```

Tambahkan `--publish` untuk memperbarui berkas laporan lokal. Setiap tanggal hanya memiliki satu hasil.

## Jadwal

[Workflow](.github/workflows/harian.yml) dijadwalkan pukul **09.17 WIB**. Eksekusi pertama yang berhasil pada tanggal tersebut di main menyimpan README, CSV dan grafik dalam satu commit. Perubahan kode juga memicu pengujian. Pull request hanya menjalankan pengujian dan pengukuran.

Untuk menjalankan ulang, pilih [Actions → Daily Algorithm Benchmark → Run workflow](https://github.com/BintangAbidzar/penghijauan/actions/workflows/harian.yml). Catatan terakhir sebelum migrasi tersedia di [arsip](tanggal.txt).
