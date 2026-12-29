const TANGGAL: &str = "2026-12-29";
const JUMLAH: u8 = 3;
const TARGET: u8 = 3;

fn main() {
    for nomor in 1..=JUMLAH {
        println!("{TANGGAL} {nomor}/{TARGET}");
    }
}
