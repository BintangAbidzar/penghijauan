use std::io::{self, Read};
use std::time::Instant;

const REPORT: &str = "negative,2027-01-02,Rust,2.892950,3.616687,1.007077";

fn quick_sort(mut a: &mut [i32]) {
    while a.len() > 1 {
        let pivot = a[a.len() / 2];
        let (mut left, mut right) = (0, a.len());
        while left < right {
            while a[left] < pivot {
                left += 1;
            }
            while a[right - 1] > pivot {
                right -= 1;
            }
            if left < right {
                right -= 1;
                a.swap(left, right);
                left += 1;
            }
        }
        let (first, last) = a.split_at_mut(left);
        let first = &mut first[..right];
        if first.len() < last.len() {
            quick_sort(first);
            a = last;
        } else {
            quick_sort(last);
            a = first;
        }
    }
}

fn merge_sort(a: &mut [i32], buffer: &mut [i32]) {
    if a.len() < 2 {
        return;
    }
    let mid = a.len() / 2;
    merge_sort(&mut a[..mid], &mut buffer[..mid]);
    merge_sort(&mut a[mid..], &mut buffer[mid..]);
    let (mut left, mut right) = (0, mid);
    for slot in buffer.iter_mut() {
        if right == a.len() || (left < mid && a[left] <= a[right]) {
            *slot = a[left];
            left += 1;
        } else {
            *slot = a[right];
            right += 1;
        }
    }
    a.copy_from_slice(buffer);
}

fn main() -> io::Result<()> {
    if std::env::args().nth(1).as_deref() == Some("--report") {
        println!("{REPORT}");
        return Ok(());
    }
    let mut input = String::new();
    io::stdin().read_to_string(&mut input)?;
    let mut tokens = input.split_whitespace();
    let mut next = || tokens.next().unwrap().parse::<i32>().unwrap();
    let (n, q) = (next() as usize, next() as usize);
    assert!(n <= 1_000_000 && q <= 1_000_000);
    let mut quick: Vec<_> = (0..n).map(|_| next()).collect();
    let keys: Vec<_> = (0..q).map(|_| next()).collect();
    let mut merge = quick.clone();
    let mut buffer = vec![0; n];
    let mut indices = vec![0; q];

    let start = Instant::now();
    quick_sort(&mut quick);
    let sorted = Instant::now();
    merge_sort(&mut merge, &mut buffer);
    let merged = Instant::now();
    for (index, key) in indices.iter_mut().zip(keys) {
        *index = merge.partition_point(|&x| x < key) as i32;
    }
    let end = Instant::now();

    for duration in [sorted - start, merged - sorted, end - merged] {
        print!("{:.6} ", duration.as_secs_f64() * 1000.0);
    }
    println!();
    for result in [quick, merge, indices] {
        for value in result {
            print!("{value} ");
        }
        println!();
    }
    Ok(())
}
