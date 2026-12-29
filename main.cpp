#include <iostream>

constexpr auto tanggal = "2026-12-29";
constexpr int jumlah = 3;
constexpr int target = 3;

int main() {
    for (int nomor = 1; nomor <= jumlah; ++nomor) {
        std::cout << tanggal << ' ' << nomor << '/' << target << '\n';
    }
}
