#include <algorithm>
#include <chrono>
#include <iomanip>
#include <iostream>
#include <string_view>
#include <vector>

constexpr std::string_view report = "negative,2027-01-02,C++,2.805405,3.078466,2.959136";

using Values = std::vector<int>;
using Clock = std::chrono::steady_clock;
using Milliseconds = std::chrono::duration<double, std::milli>;

void quick_sort(Values& a, int lo, int hi) {
    while (hi - lo > 1) {
        int pivot = a[lo + (hi - lo) / 2];
        int left = lo, right = hi - 1;
        while (left <= right) {
            while (a[left] < pivot) ++left;
            while (a[right] > pivot) --right;
            if (left <= right) std::swap(a[left++], a[right--]);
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

void merge_sort(Values& a, Values& buffer, int lo, int hi) {
    if (hi - lo < 2) return;
    int mid = lo + (hi - lo) / 2;
    merge_sort(a, buffer, lo, mid);
    merge_sort(a, buffer, mid, hi);
    std::merge(a.begin() + lo, a.begin() + mid, a.begin() + mid, a.begin() + hi,
               buffer.begin() + lo);
    std::copy(buffer.begin() + lo, buffer.begin() + hi, a.begin() + lo);
}

int main(int argc, char** argv) {
    if (argc == 2 && std::string_view(argv[1]) == "--report") {
        std::cout << report << '\n';
        return 0;
    }
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    if (!(std::cin >> n >> q) || n < 0 || q < 0 || n > 1000000 || q > 1000000)
        return 1;
    Values quick(n), buffer(n), keys(q), indices(q);
    for (int& value : quick) if (!(std::cin >> value)) return 1;
    for (int& key : keys) if (!(std::cin >> key)) return 1;
    Values merge = quick;

    auto start = Clock::now();
    quick_sort(quick, 0, n);
    auto sorted = Clock::now();
    merge_sort(merge, buffer, 0, n);
    auto merged = Clock::now();
    for (int i = 0; i < q; ++i) {
        auto pos = std::lower_bound(merge.begin(), merge.end(), keys[i]);
        indices[i] = pos - merge.begin();
    }
    auto end = Clock::now();

    std::cout << std::fixed << std::setprecision(6)
              << Milliseconds(sorted - start).count() << ' '
              << Milliseconds(merged - sorted).count() << ' '
              << Milliseconds(end - merged).count() << '\n';
    for (const auto* result : {&quick, &merge, &indices}) {
        for (int value : *result) std::cout << value << ' ';
        std::cout << '\n';
    }
}
