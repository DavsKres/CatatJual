def hitung_total(penjualan):
    total_pendapatan = sum(item['qty'] * item['harga_jual'] for item in penjualan)
    total_modal = sum(item['qty'] * item['modal'] for item in penjualan)
    return total_pendapatan, total_modal

def tampilkan_tabel(penjualan, beban):
    if not penjualan:
        print("\n[Belum ada data penjualan]")
        return

    print("\n" + "=" * 80)
    print(f"{'No':<4} {'Nama Barang':<20} {'Qty':<6} {'Harga Jual':<12} {'Modal':<12} {'Subtotal':<12}")
    print("=" * 80)
    for i, item in enumerate(penjualan, 1):
        subtotal = item['qty'] * item['harga_jual']
        print(f"{i:<4} {item['nama']:<20} {item['qty']:<6} {item['harga_jual']:<12} {item['modal']:<12} {subtotal:<12}")
    print("=" * 80)

    total_pendapatan, total_modal = hitung_total(penjualan)
    laba_bersih = total_pendapatan - total_modal - beban

    print(f"\nRINGKASAN KEUANGAN:")
    print(f"Total Pendapatan : Rp {total_pendapatan:,.0f}")
    print(f"Total Modal      : Rp {total_modal:,.0f}")
    print(f"Beban Operasional: Rp {beban:,.0f}")
    print(f"Laba Bersih      : Rp {laba_bersih:,.0f}")
    print("=" * 80)

def validasi_input(nama, qty, harga_jual, modal):
    if not nama or nama.strip() == "":
        return False, "Nama barang tidak boleh kosong"
    if not isinstance(qty, int) or qty <= 0:
        return False, "Qty harus bilangan bulat lebih dari 0"
    if harga_jual <= 0:
        return False, "Harga jual harus lebih dari 0"
    if modal < 0:
        return False, "Modal tidak boleh negatif"
    return True, ""

def main():
    penjualan = []
    beban = 0

    print("=" * 80)
    print("          CATATJUAL - Aplikasi Pencatatan Penjualan UMKM")
    print("=" * 80)

    while True:
        tampilkan_tabel(penjualan, beban)

        print("\nMENU:")
        print("1. Tambah penjualan")
        print("2. Ubah baris")
        print("3. Hapus baris")
        print("4. Isi beban operasional")
        print("5. Keluar")

        pilihan = input("\nPilih menu (1-5): ").strip()

        if pilihan == "1":
            print("\n--- Tambah Penjualan ---")
            nama = input("Nama barang: ").strip()
            try:
                qty = int(input("Qty: "))
            except ValueError:
                print("ERROR: Qty harus bilangan bulat!")
                continue
            try:
                harga_jual = float(input("Harga jual: "))
            except ValueError:
                print("ERROR: Harga jual harus angka!")
                continue
            try:
                modal = float(input("Modal per unit: "))
            except ValueError:
                print("ERROR: Modal harus angka!")
                continue

            valid, pesan = validasi_input(nama, qty, harga_jual, modal)
            if valid:
                penjualan.append({
                    'nama': nama,
                    'qty': qty,
                    'harga_jual': harga_jual,
                    'modal': modal
                })
                print("✓ Data berhasil ditambahkan!")
            else:
                print(f"ERROR: {pesan}")

        elif pilihan == "2":
            if not penjualan:
                print("ERROR: Belum ada data untuk diubah!")
                continue
            print("\n--- Ubah Baris ---")
            try:
                no = int(input("Nomor baris yang ingin diubah: "))
                if no < 1 or no > len(penjualan):
                    print("ERROR: Nomor baris tidak valid!")
                    continue
            except ValueError:
                print("ERROR: Masukkan nomor baris yang valid!")
                continue

            print(f"Data saat ini: {penjualan[no-1]}")
            nama = input("Nama baru (kosongkan untuk tidak mengubah): ").strip()
            qty_input = input("Qty baru (kosongkan untuk tidak mengubah): ").strip()
            harga_input = input("Harga jual baru (kosongkan untuk tidak mengubah): ").strip()
            modal_input = input("Modal baru (kosongkan untuk tidak mengubah): ").strip()

            # Gunakan nilai lama jika input kosong
            item = penjualan[no-1]
            nama_baru = nama if nama else item['nama']
            try:
                qty_baru = int(qty_input) if qty_input else item['qty']
                harga_baru = float(harga_input) if harga_input else item['harga_jual']
                modal_baru = float(modal_input) if modal_input else item['modal']
            except ValueError:
                print("ERROR: Input harus berupa angka yang valid!")
                continue

            valid, pesan = validasi_input(nama_baru, qty_baru, harga_baru, modal_baru)
            if valid:
                penjualan[no-1] = {
                    'nama': nama_baru,
                    'qty': qty_baru,
                    'harga_jual': harga_baru,
                    'modal': modal_baru
                }
                print("✓ Data berhasil diubah!")
            else:
                print(f"ERROR: {pesan}")

        elif pilihan == "3":
            if not penjualan:
                print("ERROR: Belum ada data untuk dihapus!")
                continue
            print("\n--- Hapus Baris ---")
            try:
                no = int(input("Nomor baris yang ingin dihapus: "))
                if no < 1 or no > len(penjualan):
                    print("ERROR: Nomor baris tidak valid!")
                    continue
            except ValueError:
                print("ERROR: Masukkan nomor baris yang valid!")
                continue

            print(f"Data yang akan dihapus: {penjualan[no-1]}")
            konfirmasi = input("Yakin ingin menghapus? (y/n): ").strip().lower()
            if konfirmasi == 'y':
                penjualan.pop(no-1)
                print("✓ Data berhasil dihapus!")
            else:
                print("Penghapusan dibatalkan.")

        elif pilihan == "4":
            print("\n--- Isi Beban Operasional ---")
            try:
                beban_baru = float(input("Masukkan beban operasional: "))
                if beban_baru < 0:
                    print("ERROR: Beban tidak boleh negatif!")
                    continue
                beban = beban_baru
                print("✓ Beban operasional berhasil diupdate!")
            except ValueError:
                print("ERROR: Beban harus berupa angka!")

        elif pilihan == "5":
            print("\n" + "=" * 80)
            print("RINGKASAN AKHIR")
            print("=" * 80)
            tampilkan_tabel(penjualan, beban)
            print("\nTerima kasih telah menggunakan CatatJual!")
            break

        else:
            print("ERROR: Pilihan tidak ada!")

if __name__ == "__main__":
    main()
