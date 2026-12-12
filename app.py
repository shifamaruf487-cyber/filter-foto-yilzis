import streamlit as st
import numpy as np
from PIL import Image
import io

st.set_page_config(
    page_title="Filter Foto YILLZISS",
    page_icon="📸",
    layout="centered"
)

st.title("📸 FILTER FOTO YILLZISS")
st.subheader("Implementasi Aljabar Linear")
st.write("Kelompok YILLZISS")

st.divider()

foto = st.file_uploader(
    "Pilih foto dari HP atau laptop",
    type=["jpg", "jpeg", "png"]
)

if foto is not None:
    gambar_asli = Image.open(foto).convert("RGB")
    matriks_foto = np.array(gambar_asli, dtype=np.float32)

    st.subheader("Foto Asli")
    st.image(gambar_asli, use_container_width=True)

    pilihan = st.selectbox(
        "Pilih filter foto:",
        [
            "Asli",
            "Lebih Terang",
            "Lebih Gelap",
            "Hitam Putih",
            "Sepia"
        ]
    )

    hasil = matriks_foto.copy()

    if pilihan == "Lebih Terang":
        M = np.array([
            [1.2, 0, 0],
            [0, 1.2, 0],
            [0, 0, 1.2]
        ])
        hasil = hasil @ M.T

    elif pilihan == "Lebih Gelap":
        M = np.array([
            [0.5, 0, 0],
            [0, 0.5, 0],
            [0, 0, 0.5]
        ])
        hasil = hasil @ M.T

    elif pilihan == "Hitam Putih":
        M = np.array([
            [0.299, 0.587, 0.114],
            [0.299, 0.587, 0.114],
            [0.299, 0.587, 0.114]
        ])
        hasil = hasil @ M.T

    elif pilihan == "Sepia":
        M = np.array([
            [0.393, 0.769, 0.189],
            [0.349, 0.686, 0.168],
            [0.272, 0.534, 0.131]
        ])
        hasil = hasil @ M.T

    hasil = np.clip(hasil, 0, 255).astype(np.uint8)
    st.divider()
    st.subheader("Proses Perhitungan Matriks")

    if pilihan == "Asli":
        st.write("Foto ditampilkan tanpa perubahan matriks filter.")

    else:
        st.write("Matriks filter yang digunakan:")
        st.code(str(M))

        rgb_awal = matriks_foto[0, 0]
        rgb_hasil = rgb_awal @ M.T

        st.write("Contoh perhitungan satu piksel foto:")
        st.write("RGB awal (R, G, B):", rgb_awal.astype(int).tolist())

        st.write("Perkalian matriks:")
        st.code(
            f"M x RGB = {rgb_hasil.tolist()}"
        )

        st.write(
            "RGB setelah filter:",
            rgb_hasil.astype(int).tolist()
        )
    gambar_hasil = Image.fromarray(hasil)

    st.divider()
    st.subheader("Hasil Filter")
    st.image(gambar_hasil, use_container_width=True)

    buffer = io.BytesIO()
    gambar_hasil.save(buffer, format="PNG")

    st.download_button(
        label="⬇️ SIMPAN HASIL FOTO",
        data=buffer.getvalue(),
        file_name="hasil_filter_yillziss.png",
        mime="image/png"
    )

else:
    st.info("Silakan pilih foto terlebih dahulu.")

st.divider()
st.caption("YILLZISS | Aljabar Linear")