#include <stdio.h>

static const char tanggal[] = "2027-01-01";
static const int jumlah = 4;
static const int target = 4;

int main(void) {
    for (int nomor = 1; nomor <= jumlah; ++nomor) {
        printf("%s %d/%d\n", tanggal, nomor, target);
    }
    return 0;
}
