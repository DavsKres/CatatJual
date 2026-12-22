import streamlit as st

# Inisialisasi data
if 'penjualan' not in st.session_state:
    st.session_state.penjualan = []
if 'beban' not in st.session_state:
    st.session_state.beban = 0

st.title("CatatJual - Pencatatan Penjualan UMKM")

# Hitung total
total_pendapatan = 0
total_modal = 0
for item in st.session_state.penjualan:
    total_pendapatan = total_pendapatan + (item['qty'] * item['harga_jual'])
    total_modal = total_modal + (item['qty'] * item['modal'])

laba_bersih = total_pendapatan - total_modal - st.session_state.beban

# Tampilkan ringkasan
st.subheader("Ringkasan Keuangan")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Pendapatan", f"Rp {total_pendapatan:,.0f}")
col2.metric("Total Modal", f"Rp {total_modal:,.0f}")
col3.metric("Beban Operasional", f"Rp {st.session_state.beban:,.0f}")
col4.metric("Laba Bersih", f"Rp {laba_bersih:,.0f}")

# Tampilkan tabel
st.subheader("Data Penjualan")
if st.session_state.penjualan:
    st.table(st.session_state.penjualan)
else:
    st.write("Belum ada data penjualan")

st.divider()

# Menu
st.subheader("Menu")

# Tab untuk setiap menu
tab1, tab2, tab3, tab4 = st.tabs(["Tambah Penjualan", "Ubah Baris", "Hapus Baris", "Beban Operasional"])

# Tab 1: Tambah Penjualan
with tab1:
    st.write("Tambah data penjualan baru")
    nama = st.text_input("Nama Barang", key="nama_baru")
    qty = st.number_input("Qty", min_value=1, step=1, key="qty_baru")
    harga_jual = st.number_input("Harga Jual", min_value=1, key="harga_baru")
    modal = st.number_input("Modal per Unit", min_value=0, key="modal_baru")

    if st.button("Tambah", key="btn_tambah"):
        if nama == "":
            st.error("Nama barang tidak boleh kosong!")
        else:
            st.session_state.penjualan.append({
                'nama': nama,
                'qty': qty,
                'harga_jual': harga_jual,
                'modal': modal
            })
            st.success("Data berhasil ditambahkan!")
            st.rerun()

# Tab 2: Ubah Baris
with tab2:
    st.write("Ubah data penjualan")
    if st.session_state.penjualan:
        no_ubah = st.number_input("Nomor baris yang ingin diubah", min_value=1, max_value=len(st.session_state.penjualan), step=1, key="no_ubah")
        item = st.session_state.penjualan[no_ubah - 1]

        with st.form(key="form_ubah"):
            st.write(f"Data baris {no_ubah}: {item}")
            nama_ubah = st.text_input("Nama Barang", value=item['nama'])
            qty_ubah = st.number_input("Qty", min_value=1, step=1, value=item['qty'])
            harga_ubah = st.number_input("Harga Jual", min_value=1, value=item['harga_jual'])
            modal_ubah = st.number_input("Modal per Unit", min_value=0, value=item['modal'])

            submitted = st.form_submit_button("Ubah")
            if submitted:
                if nama_ubah == "":
                    st.error("Nama barang tidak boleh kosong!")
                else:
                    st.session_state.penjualan[no_ubah - 1] = {
                        'nama': nama_ubah,
                        'qty': qty_ubah,
                        'harga_jual': harga_ubah,
                        'modal': modal_ubah
                    }
                    st.success("Data berhasil diubah!")
                    st.rerun()
    else:
        st.write("Belum ada data untuk diubah")

# Tab 3: Hapus Baris
with tab3:
    st.write("Hapus data penjualan")
    if st.session_state.penjualan:
        no_hapus = st.number_input("Nomor baris yang ingin dihapus", min_value=1, max_value=len(st.session_state.penjualan), step=1, key="no_hapus")
        if st.button("Hapus", key="btn_hapus"):
            st.session_state.penjualan.pop(no_hapus - 1)
            st.success("Data berhasil dihapus!")
            st.rerun()
    else:
        st.write("Belum ada data untuk dihapus")

# Tab 4: Beban Operasional
with tab4:
    st.write("Input beban operasional")
    beban_baru = st.number_input("Beban Operasional", min_value=0, value=st.session_state.beban, key="beban_baru")
    if st.button("Simpan Beban", key="btn_beban"):
        st.session_state.beban = beban_baru
        st.success("Beban operasional berhasil diupdate!")
        st.rerun()
