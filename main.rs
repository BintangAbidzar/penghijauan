const TANGGAL: &str = "2027-01-01";
const JUMLAH: u8 = 2;
const TARGET: u8 = 4;

fn main() {
    for nomor in 1..=JUMLAH {
        println!("{TANGGAL} {nomor}/{TARGET}");
    }
}
