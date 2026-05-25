import streamlit as st

# ==========================================
# KELAS NODE KATEGORI
# ==========================================
class KategoriNode:
    def __init__(self, nama_kategori):
        self.nama = nama_kategori
        self.sub_kategori = []

    def tambah_sub(self, node_kategori):
        self.sub_kategori.append(node_kategori)
    
    # mengubah fungsi print menjadi return string agar bisa di tampilkan di web
    def dapatkan_tree_string(self, level=0):
        indentasi = "    " * level
        simbol = "↳ " if level > 0 else " + "
        hasil = f"{indentasi}{simbol}{self.nama}\n"
        
        for sub in self.sub_kategori:
            hasil += sub.dapatkan_tree_string(level + 1)
        return hasil

    def cari_node(self, target_nama):
        # Mencari node spesifik untuk menambahkan anak di bawahnya
        if self.nama.lower() == target_nama.lower():
            return self
            
        for sub in self.sub_kategori:
            hasil = sub.cari_node(target_nama)
            if hasil:
                return hasil
                
        return None

    def cari_jalur(self, target, path=""):
        # Mencari jalur lengkap (breadcrumb) seperti studi kasus sebelumnya
        jalur_saat_ini = path + " > " + self.nama if path else self.nama
        
        if self.nama.lower() == target.lower():
            return jalur_saat_ini
            
        for sub in self.sub_kategori:
            hasil = sub.cari_jalur(target, jalur_saat_ini)
            if hasil:
                return hasil
                
        return None

# ====================================
# PROGRAM UTAMA (STREAMLIT)
# ====================================
st.set_page_config(page_title="struktur kategori", page_icon=" +")

st.title(" Pembuat Struktur Kategori")
st.write("Aplikasi interaktif untuk mensimulasikan strukrur data tree.")

# Insialisasi session state untuk menyimpan struktur Tree agar tidak hilang saat halaman di-refresh
if 'root' not in st.session_state:
    st.session_state.root = None

# jika root belum di buat, tampilkan form pembuatan root
if st.session_state.root is None:
    st.info("Sistem belum memiliki kategori utama. silahkan buat terelebih dahulu.")
    nama_root = st.text_input("masukkan nama kategori utama (Root):", value ="toko saya")
    
    if st.button("Buat kategori utama", type="primary"):
        st.session_state.root = KategoriNode(nama_root)

# jika root sudah ada, tampilkan menu utama memnggunakan tabs
else:
    root= st.session_state.root
    

    # Mengganti menu CLI dengan sistem tab yang lebih modern
    tab1, tab2, tab3 = st.tabs(["Lihat Struktur", "Tambah Sub-kategori", " Cari jalur"])
    
    #TAB 1 : lihat struktur
    with tab1:
        st.subheader("Struktur Kategori Saat Ini")
        tree_teks = root.dapatkan_tree_string()
        # Menggunakan st.code agar format indeteksi (Spasi) tetap rapi
        st.code(tree_teks, language="text")
        
    # TAB 2: tambah sub-kategori
    with tab2:
        st.subheader("Tambah Cabang Baru")
        induk_nama = st.text_input("Nama kategori induk tempat cabang di tambahkan:")
        anak_mama = st.text_input("Nama sub-kategori baru:")
        
        if st.button("tambah kategori"):
            if induk_nama and anak_mama:
                induk_node = root.cari_node(induk_nama)
                if induk_node:
                    induk_node.tambah_sub(KategoriNode(anak_mama))
                    st.success(f"Berhasil menambahkan '{anak_mama}' di bawah '{induk_node.nama}'!")
                else:
                    st.warning("Harap isi kedua kolom di atas.")
    
    # TAB3: CARI JALUR
    with tab3:
        st.subheader("Pencarian Breadcrumb")
        target_cari = st.text_input("Nama kategori yang ingin dicari jalurnya:")
        
        if st.button("Cari Jalur"):
            if target_cari:
                hasil = root.cari_jalur(target_cari)
                if hasil:
                    st.success("ditemukan!")
                    st.info(f"jalur: {hasil}")
                else:
                    st.eror(f"Kategori '{target_cari}' tidak ditemukan dalam sistem.")
            else:
                st.warning("Harap isi nama kategori yang di cari")
                
    
    # Tombol reset
    st.divider()
    if st.button("Reset sistem / Mulai dari awal"):
        st.session_state.root = None
        st.rerun()
              
                    
        
        





