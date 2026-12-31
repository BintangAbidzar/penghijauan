#include <iostream>

constexpr auto tanggal = "2026-12-31";
constexpr int jumlah = 2;
constexpr int target = 8;

int main() {
    for (int nomor = 1; nomor <= jumlah; ++nomor) {
        std::cout << tanggal << ' ' << nomor << '/' << target << '\n';
    }
}
