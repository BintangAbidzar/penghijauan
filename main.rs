const TANGGAL: &str = "2026-12-28";
const JUMLAH: u8 = 3;
const TARGET: u8 = 5;

fn main() {
    for nomor in 1..=JUMLAH {
        println!("{TANGGAL} {nomor}/{TARGET}");
    }
}
