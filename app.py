from datetime import datetime
from pathlib import Path
import pandas as pd
import streamlit as st

# =========================================================
# 1. KONFIGURASI HALAMAN & GAYA TAMPILAN (BIRU DONGKER)
# =========================================================
st.set_page_config(
    page_title="Sistem Informasi Pelaporan Kerusakan Fasilitas Umum",
    page_icon="🛠️",
    layout="wide",
)

st.markdown(
    """
    <style>
        /* Latar utama halaman */
        .stApp {
            background-color: #F4F7FB;
            color: #0F172A;
        }

        /* Sidebar biru dongker */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0B1F3A 0%, #102A4C 100%);
            border-right: 1px solid #1E3A5F;
            min-width: 265px !important;
            max-width: 285px !important;
        }
        [data-testid="stSidebar"] > div:first-child {
            padding-top: 1.4rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }
        [data-testid="stSidebar"] h2 {
            color: #FFFFFF !important;
            font-size: 1.35rem !important;
            font-weight: 700 !important;
            margin-bottom: 0.25rem !important;
        }
        [data-testid="stSidebar"] .sidebar-desc {
            color: #CBD5E1;
            font-size: 0.9rem;
            line-height: 1.45;
            margin-bottom: 0.5rem;
        }
        [data-testid="stSidebar"] .nav-section-title {
            color: #93C5FD;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            margin-top: 0.4rem;
            margin-bottom: 0.65rem;
            padding-left: 0.25rem;
        }
        [data-testid="stSidebar"] hr {
            border-color: rgba(255, 255, 255, 0.14);
            margin: 1rem 0;
        }

        /* Tombol navigasi di sidebar */
        [data-testid="stSidebar"] .stButton > button {
            width: 100%;
            justify-content: flex-start !important;
            text-align: left !important;
            padding: 0.65rem 0.9rem !important;
            margin-bottom: 0.35rem !important;
            border-radius: 10px !important;
            font-size: 0.96rem !important;
            line-height: 1.3 !important;
            transition: all 0.15s ease;
        }
        [data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background-color: #2563EB !important;
            border: 1px solid #60A5FA !important;
            color: #FFFFFF !important;
            font-weight: 700 !important;
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
        }
        [data-testid="stSidebar"] .stButton > button[kind="secondary"] {
            background-color: rgba(255, 255, 255, 0.04) !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            color: #E2E8F0 !important;
            font-weight: 500 !important;
        }
        [data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
            background-color: rgba(255, 255, 255, 0.12) !important;
            border-color: rgba(147, 197, 253, 0.45) !important;
            color: #FFFFFF !important;
        }

        /* Kartu info kecil di bagian bawah sidebar */
        .sidebar-info-box {
            background-color: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 10px;
            padding: 0.8rem 0.9rem;
            color: #E2E8F0;
            font-size: 0.88rem;
            line-height: 1.5;
        }

        /* Header / Banner sistem */
        .hero-banner {
            background: linear-gradient(120deg, #0F294A 0%, #1E3A8A 100%);
            color: #FFFFFF;
            padding: 1.35rem 1.6rem;
            border-radius: 14px;
            margin-bottom: 1.2rem;
            box-shadow: 0 8px 20px rgba(15, 41, 74, 0.14);
        }
        .hero-banner h1 {
            color: #FFFFFF !important;
            font-size: 1.55rem;
            font-weight: 700;
            margin: 0 0 0.35rem 0;
            line-height: 1.25;
        }
        .hero-banner p {
            color: #DBEAFE !important;
            font-size: 0.94rem;
            margin: 0;
        }

        .page-title {
            color: #0F294A !important;
            font-size: 1.45rem;
            font-weight: 700;
            margin-bottom: 0.2rem;
        }
        .page-subtitle {
            color: #475569;
            font-size: 0.95rem;
            margin-bottom: 1.2rem;
        }

        /* Kartu metrik */
        [data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #DCE5F2;
            border-top: 4px solid #1E3A8A;
            border-radius: 12px;
            padding: 0.9rem 1.1rem;
            box-shadow: 0 3px 10px rgba(15, 41, 74, 0.05);
        }
        [data-testid="stMetricLabel"] {
            color: #475569 !important;
            font-weight: 600;
        }
        [data-testid="stMetricValue"] {
            color: #0F294A !important;
            font-weight: 700;
        }

        /* Container ber-border (st.container(border=True)) */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF;
            border: 1px solid #DCE5F2 !important;
            border-radius: 12px !important;
            padding: 0.35rem 0.5rem;
            box-shadow: 0 3px 12px rgba(15, 41, 74, 0.05);
        }

        /* Tombol utama di area konten */
        .main .stButton > button[kind="primary"],
        .main .stFormSubmitButton > button[kind="primary"] {
            background-color: #1E3A8A !important;
            border: 1px solid #1E3A8A !important;
            color: #FFFFFF !important;
            font-weight: 600;
            border-radius: 8px;
        }
        .main .stButton > button[kind="primary"]:hover,
        .main .stFormSubmitButton > button[kind="primary"]:hover {
            background-color: #0F294A !important;
            border-color: #0F294A !important;
        }
        .main .stButton > button[kind="secondary"] {
            background-color: #F8FAFC;
            color: #0F294A;
            border: 1px solid #CBD5E1;
            border-radius: 8px;
            font-weight: 500;
        }
        .main .stButton > button[kind="secondary"]:hover {
            background-color: #EFF6FF;
            border-color: #1E3A8A;
            color: #0F294A;
        }

        /* Footer */
        .footer {
            text-align: center;
            color: #475569;
            font-size: 0.85rem;
            margin-top: 2.5rem;
            padding: 1rem 0.5rem;
            border-top: 1px solid #DCE5F2;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# 2. KONSTANTA & PENYIMPANAN DATA
# =========================================================
DATA_FILE = Path("laporan_fasilitas.csv")
KOLOM_DATA = [
    "ID",
    "Tanggal",
    "Nama Pelapor",
    "No HP",
    "Jenis Kerusakan",
    "Lokasi",
    "Deskripsi",
    "Status",
]
JENIS_KERUSAKAN = [
    "Jalan Rusak / Berlubang",
    "Lampu Penerangan Jalan Mati",
    "Saluran Air / Drainase Tersumbat",
    "Fasilitas Taman / Trotoar Rusak",
    "Jembatan / Rambu Lalu Lintas",
    "Fasilitas Umum Lainnya",
]
STATUS = ["Menunggu", "Diproses", "Selesai"]


def muat_data() -> pd.DataFrame:
    if not DATA_FILE.exists():
        df_kosong = pd.DataFrame(columns=KOLOM_DATA)
        df_kosong.to_csv(DATA_FILE, index=False)
        return df_kosong
    df_baca = pd.read_csv(DATA_FILE, dtype=str).fillna("")
    for kolom in KOLOM_DATA:
        if kolom not in df_baca.columns:
            df_baca[kolom] = ""
    return df_baca[KOLOM_DATA]


def simpan_data(df_simpan: pd.DataFrame) -> None:
    df_simpan[KOLOM_DATA].to_csv(DATA_FILE, index=False)


def tambah_laporan(
    nama: str, hp: str, jenis: str, lokasi: str, deskripsi: str
) -> str:
    df_sekarang = muat_data()
    nomor_urut = len(df_sekarang) + 1
    id_baru = f"LPR-{datetime.now().strftime('%Y%m%d')}-{nomor_urut:03d}"
    baris_baru = {
        "ID": id_baru,
        "Tanggal": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Nama Pelapor": nama,
        "No HP": hp,
        "Jenis Kerusakan": jenis,
        "Lokasi": lokasi,
        "Deskripsi": deskripsi,
        "Status": "Menunggu",
    }
    df_update = pd.concat(
        [df_sekarang, pd.DataFrame([baris_baru])], ignore_index=True
    )
    simpan_data(df_update)
    return id_baru


# =========================================================
# 3. NAVIGASI HALAMAN
# =========================================================
MENU_ITEMS = [
    ("Dashboard", "🏠  Dashboard"),
    ("Buat Laporan", "📝  Buat Laporan"),
    ("Daftar Laporan", "📋  Daftar Laporan"),
    ("Rekapitulasi", "📊  Rekapitulasi"),
]

if "halaman" not in st.session_state:
    st.session_state.halaman = "Dashboard"


def pindah_menu(nama_halaman: str) -> None:
    st.session_state.halaman = nama_halaman


with st.sidebar:
    st.markdown("## 🛠️ Lapor Fasilitas")
    st.markdown(
        '<div class="sidebar-desc">Sistem Informasi Pelaporan Kerusakan Fasilitas Umum</div>',
        unsafe_allow_html=True,
    )
    st.divider()
    st.markdown(
        '<div class="nav-section-title">Menu Navigasi</div>',
        unsafe_allow_html=True,
    )

    for nama_halaman, label_tampil in MENU_ITEMS:
        is_aktif = st.session_state.halaman == nama_halaman
        if st.button(
            label_tampil,
            key=f"nav_{nama_halaman}",
            type="primary" if is_aktif else "secondary",
            use_container_width=True,
        ):
            if not is_aktif:
                st.session_state.halaman = nama_halaman
                st.rerun()

    st.divider()
    st.markdown(
        """
        <div class="sidebar-info-box">
            Sampaikan laporan kerusakan fasilitas di lingkungan sekitar agar mudah diteruskan dan dipantau penanganannya.
        </div>
        """,
        unsafe_allow_html=True,
    )

halaman = st.session_state.halaman
df = muat_data()

# =========================================================
# 4. DASHBOARD
# =========================================================
if halaman == "Dashboard":
    st.markdown(
        """
        <div class="hero-banner">
            <h1>Sistem Informasi Pelaporan Kerusakan Fasilitas Umum</h1>
            <p>Layanan pelaporan kerusakan fasilitas umum di lingkungan sekitar agar mudah diteruskan dan dipantau penanganannya.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Total Laporan", len(df))
    k2.metric("Menunggu", int((df["Status"] == "Menunggu").sum()))
    k3.metric("Diproses", int((df["Status"] == "Diproses").sum()))
    k4.metric("Selesai", int((df["Status"] == "Selesai").sum()))

    st.write("")
    col_kiri, col_kanan = st.columns([2, 1], gap="large")

    with col_kiri:
        with st.container(border=True):
            st.markdown("### 📝 Laporan Terbaru")
            if df.empty:
                st.info("Belum ada laporan masuk.")
            else:
                st.dataframe(
                    df.iloc[::-1].head(5),
                    use_container_width=True,
                    hide_index=True,
                )

    with col_kanan:
        with st.container(border=True):
            st.markdown("### ⚡ Aksi Cepat")
            st.caption("Pilih layanan yang ingin dibuka.")
            st.button(
                "＋  Buat Laporan Baru",
                key="dashboard_buat",
                use_container_width=True,
                type="primary",
                on_click=pindah_menu,
                args=("Buat Laporan",),
            )
            st.button(
                "▤  Daftar Laporan",
                key="dashboard_daftar",
                use_container_width=True,
                on_click=pindah_menu,
                args=("Daftar Laporan",),
            )
            st.button(
                "▥  Rekapitulasi",
                key="dashboard_rekap",
                use_container_width=True,
                on_click=pindah_menu,
                args=("Rekapitulasi",),
            )

    st.write("")
    with st.container(border=True):
        st.markdown("### 📊 Statistik Jenis Kerusakan")
        if df.empty:
            st.info("Grafik akan ditampilkan setelah ada laporan masuk.")
        else:
            rekap = (
                df.groupby("Jenis Kerusakan")
                .size()
                .reset_index(name="Jumlah Laporan")
            )
            rekap = rekap.sort_values("Jumlah Laporan", ascending=False)
            st.bar_chart(
                rekap.set_index("Jenis Kerusakan"),
                horizontal=True,
                color="#1E3A8A",
            )

# =========================================================
# 5. BUAT LAPORAN
# =========================================================
elif halaman == "Buat Laporan":
    st.markdown(
        '<div class="page-title">Formulir Pelaporan Kerusakan</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-subtitle">Isi data pelapor, jenis kerusakan, dan lokasi kerusakan fasilitas umum di sekitar Anda.</div>',
        unsafe_allow_html=True,
    )
    with st.container(border=True):
        st.markdown("### Informasi Pelapor")
        with st.form("form_laporan", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                nama = st.text_input(
                    "Nama Pelapor *", placeholder="Masukkan nama lengkap pelapor"
                )
            with col2:
                hp = st.text_input(
                    "Nomor HP / WhatsApp", placeholder="Contoh: 081234567890"
                )
            st.markdown("### Informasi Kerusakan")
            jenis = st.selectbox("Jenis Kerusakan *", JENIS_KERUSAKAN)
            lokasi = st.text_input(
                "Lokasi Kerusakan *",
                placeholder="Contoh: Jl. Raya Bogor KM 24, dekat halte",
            )
            deskripsi = st.text_area(
                "Deskripsi Kerusakan",
                placeholder="Jelaskan kondisi kerusakan dan patokan lokasi...",
                height=120,
            )
            st.caption("* Wajib diisi.")
            kirim = st.form_submit_button(
                "📨  Kirim Laporan", type="primary", use_container_width=True
            )
    if kirim:
        if not nama.strip() or not lokasi.strip():
            st.error("Nama pelapor dan lokasi kerusakan wajib diisi.")
        else:
            id_baru = tambah_laporan(
                nama.strip(), hp.strip(), jenis, lokasi.strip(), deskripsi.strip()
            )
            st.success(f"Laporan berhasil dikirim. Nomor laporan: {id_baru}")
            st.info("Simpan nomor laporan tersebut untuk referensi.")

# =========================================================
# 6. DAFTAR LAPORAN
# =========================================================
elif halaman == "Daftar Laporan":
    st.markdown(
        '<div class="page-title">Daftar Laporan Masyarakat</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-subtitle">Lihat, cari, dan perbarui status laporan kerusakan fasilitas umum.</div>',
        unsafe_allow_html=True,
    )
    df = muat_data()
    with st.container(border=True):
        st.markdown("### Filter dan Pencarian")
        if df.empty:
            st.info("Belum ada laporan yang tersimpan.")
        else:
            cari = st.text_input(
                "Cari laporan",
                placeholder="Cari ID, nama pelapor, atau lokasi...",
            )
            f1, f2 = st.columns(2)
            with f1:
                filter_jenis = st.selectbox(
                    "Jenis Kerusakan", ["Semua"] + JENIS_KERUSAKAN
                )
            with f2:
                filter_status = st.selectbox(
                    "Status Laporan", ["Semua"] + STATUS
                )
            tampil = df.copy()
            if cari.strip():
                kolom_cari = tampil[["ID", "Nama Pelapor", "Lokasi"]].astype(str)
                mask = kolom_cari.apply(
                    lambda kol: kol.str.contains(
                        cari.strip(), case=False, na=False, regex=False
                    )
                ).any(axis=1)
                tampil = tampil[mask]
            if filter_jenis != "Semua":
                tampil = tampil[tampil["Jenis Kerusakan"] == filter_jenis]
            if filter_status != "Semua":
                tampil = tampil[tampil["Status"] == filter_status]
            st.caption(f"Menampilkan {len(tampil)} dari {len(df)} laporan.")
            st.dataframe(
                tampil.iloc[::-1], use_container_width=True, hide_index=True
            )

    if not df.empty:
        st.write("")
        with st.container(border=True):
            st.markdown("### ⚙️ Pengelolaan Status Laporan")
            id_pilihan = st.selectbox(
                "Pilih ID Laporan", df["ID"].iloc[::-1].tolist()
            )
            data_pilihan = df[df["ID"] == id_pilihan].iloc[0]
            status_lama = data_pilihan["Status"]
            status_baru = st.selectbox(
                "Status terbaru",
                STATUS,
                index=STATUS.index(status_lama) if status_lama in STATUS else 0,
            )
            if st.button("Simpan Perubahan Status", type="primary"):
                df.loc[df["ID"] == id_pilihan, "Status"] = status_baru
                simpan_data(df)
                st.success(f"Status laporan {id_pilihan} berhasil diperbarui.")
                st.rerun()

# =========================================================
# 7. REKAPITULASI
# =========================================================
elif halaman == "Rekapitulasi":
    st.markdown(
        '<div class="page-title">Rekapitulasi Laporan</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="page-subtitle">Ringkasan jumlah laporan berdasarkan jenis kerusakan dan status penanganan.</div>',
        unsafe_allow_html=True,
    )
    df = muat_data()
    if df.empty:
        st.info("Belum ada data untuk direkap.")
    else:
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Laporan", len(df))
        m2.metric("Jenis Kerusakan", df["Jenis Kerusakan"].nunique())
        m3.metric("Lokasi Dilaporkan", df["Lokasi"].nunique())
        st.write("")
        rekap_jenis = (
            df.groupby("Jenis Kerusakan")
            .size()
            .reset_index(name="Jumlah Laporan")
        )
        rekap_jenis = rekap_jenis.sort_values("Jumlah Laporan", ascending=False)
        rekap_status = (
            df.groupby("Status")
            .size()
            .reindex(STATUS, fill_value=0)
            .reset_index(name="Jumlah Laporan")
        )
        kiri, kanan = st.columns(2, gap="large")
        with kiri:
            with st.container(border=True):
                st.markdown("### 🛠️ Berdasarkan Jenis Kerusakan")
                st.dataframe(
                    rekap_jenis, use_container_width=True, hide_index=True
                )
        with kanan:
            with st.container(border=True):
                st.markdown("### 📌 Berdasarkan Status")
                st.dataframe(
                    rekap_status, use_container_width=True, hide_index=True
                )
        st.write("")
        with st.container(border=True):
            st.markdown("### 📊 Grafik Jenis Kerusakan")
            st.bar_chart(
                rekap_jenis.set_index("Jenis Kerusakan"),
                horizontal=True,
                color="#1E3A8A",
            )
        st.write("")
        with st.container(border=True):
            st.markdown("### 📊 Grafik Status Laporan")
            st.bar_chart(rekap_status.set_index("Status"), color="#0F294A")

# =========================================================
# 8. FOOTER
# =========================================================
st.markdown(
    '<div class="footer">© Sistem Informasi Pelaporan Kerusakan Fasilitas Umum</div>',
    unsafe_allow_html=True,
)