#include <stdio.h>

static const char tanggal[] = "2026-12-31";
static const int jumlah = 7;
static const int target = 8;

int main(void) {
    for (int nomor = 1; nomor <= jumlah; ++nomor) {
        printf("%s %d/%d\n", tanggal, nomor, target);
    }
    return 0;
}
