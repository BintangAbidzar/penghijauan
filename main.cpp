#include <iostream>

constexpr auto tanggal = "2026-12-28";
constexpr int jumlah = 4;
constexpr int target = 5;

int main() {
    for (int nomor = 1; nomor <= jumlah; ++nomor) {
        std::cout << tanggal << ' ' << nomor << '/' << target << '\n';
    }
}
