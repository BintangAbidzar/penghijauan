#include <iostream>

constexpr auto tanggal = "2026-12-30";
constexpr int jumlah = 7;
constexpr int target = 8;

int main() {
    for (int nomor = 1; nomor <= jumlah; ++nomor) {
        std::cout << tanggal << ' ' << nomor << '/' << target << '\n';
    }
}
