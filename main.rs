const TANGGAL: &str = "2026-12-30";
const JUMLAH: u8 = 2;
const TARGET: u8 = 8;

fn main() {
    for nomor in 1..=JUMLAH {
        println!("{TANGGAL} {nomor}/{TARGET}");
    }
}
