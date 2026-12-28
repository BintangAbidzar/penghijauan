#include <iostream>

constexpr auto tanggal = "2026-12-27";
constexpr int jumlah = 8;
constexpr int target = 8;

int main() {
    for (int nomor = 1; nomor <= jumlah; ++nomor) {
        std::cout << tanggal << ' ' << nomor << '/' << target << '\n';
    }
}
