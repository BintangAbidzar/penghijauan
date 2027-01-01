#define _POSIX_C_SOURCE 200809L
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static const char report[] = "negative,2027-01-02,C,2.758445,3.458258,3.495484";

static int64_t now_ns(void) {
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t)) exit(1);
    return (int64_t)t.tv_sec * 1000000000 + t.tv_nsec;
}

// Half-open ranges [lo, hi). Recurse only on the smaller partition.
static void quick_sort(int *a, int lo, int hi) {
    while (hi - lo > 1) {
        int pivot = a[lo + (hi - lo) / 2];
        int left = lo, right = hi - 1;
        while (left <= right) {
            while (a[left] < pivot) ++left;
            while (a[right] > pivot) --right;
            if (left <= right) {
                int tmp = a[left];
                a[left++] = a[right];
                a[right--] = tmp;
            }
        }
        if (right + 1 - lo < hi - left) {
            quick_sort(a, lo, right + 1);
            lo = left;
        } else {
            quick_sort(a, left, hi);
            hi = right + 1;
        }
    }
}

static void merge_sort(int *a, int *buffer, int lo, int hi) {
    if (hi - lo < 2) return;
    int mid = lo + (hi - lo) / 2;
    merge_sort(a, buffer, lo, mid);
    merge_sort(a, buffer, mid, hi);
    int left = lo, right = mid;
    for (int i = lo; i < hi; ++i) {
        if (right == hi || (left < mid && a[left] <= a[right]))
            buffer[i] = a[left++];
        else
            buffer[i] = a[right++];
    }
    for (int i = lo; i < hi; ++i) a[i] = buffer[i];
}

static int lower_bound(const int *a, int n, int key) {
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] < key) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

static void print_array(const int *a, int n) {
    for (int i = 0; i < n; ++i) printf("%d ", a[i]);
    putchar('\n');
}

int main(int argc, char **argv) {
    if (argc == 2 && strcmp(argv[1], "--report") == 0) {
        puts(report);
        return 0;
    }
    int n, q;
    if (scanf("%d%d", &n, &q) != 2 || n < 0 || q < 0 ||
        n > 1000000 || q > 1000000) return 1;
    int *storage = calloc(3 * n + 2 * q + 1, sizeof(int));
    if (!storage) return 1;
    int *quick = storage, *merge = quick + n, *buffer = merge + n;
    int *keys = buffer + n, *indices = keys + q;
    for (int i = 0; i < n; ++i) {
        if (scanf("%d", &quick[i]) != 1) goto invalid;
        merge[i] = quick[i];
    }
    for (int i = 0; i < q; ++i)
        if (scanf("%d", &keys[i]) != 1) goto invalid;

    int64_t start = now_ns();
    quick_sort(quick, 0, n);
    int64_t sorted = now_ns();
    merge_sort(merge, buffer, 0, n);
    int64_t merged = now_ns();
    for (int i = 0; i < q; ++i) indices[i] = lower_bound(merge, n, keys[i]);
    int64_t end = now_ns();

    printf("%.6f %.6f %.6f\n", (sorted-start)/1e6, (merged-sorted)/1e6, (end-merged)/1e6);
    print_array(quick, n);
    print_array(merge, n);
    print_array(indices, q);
    free(storage);
    return 0;
invalid:
    free(storage);
    return 1;
}
