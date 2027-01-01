#include <iostream>

constexpr auto tanggal = "2027-01-01";
constexpr int jumlah = 4;
constexpr int target = 4;

int main() {
    for (int nomor = 1; nomor <= jumlah; ++nomor) {
        std::cout << tanggal << ' ' << nomor << '/' << target << '\n';
    }
}
