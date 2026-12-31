const TANGGAL: &str = "2026-12-31";
const JUMLAH: u8 = 7;
const TARGET: u8 = 8;

fn main() {
    for nomor in 1..=JUMLAH {
        println!("{TANGGAL} {nomor}/{TARGET}");
    }
}
