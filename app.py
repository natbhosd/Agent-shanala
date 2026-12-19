import streamlit as st
import random

st.set_page_config(page_title="Agent Shanala", page_icon="👗")
st.title("👗 Agent Shanala Boutique")
st.write("Karawaci, Tangerang | Shellasaukia Original Ready")
st.write("Isi produknya, agent bikinin script + caption + cover")

nama = st.text_input("Nama gamis", "Shellasaukia Dress Monogram")
harga = st.number_input("Harga (Rp)", value=744000, step=1000)
ld = st.number_input("LD", value=110)
pb = st.number_input("Panjang Baju", value=140)
warna = st.text_input("Warna ready", "Mocca, Hitam")
bb = st.number_input("BB istri / model (kg)", value=65)
bahan = st.text_input("Bahan / detail", "adem, jatuh, ada payet, busui friendly")

if st.button("Buatin Kontennya"):
    harga_txt = f"Rp{harga:,.0f}".replace(",", ".")
    hook = random.choice([
        f"BB {bb}kg pakai LD {ld} ternyata segini Bun",
        f"Jangan beli {nama} sebelum lihat detailnya",
        f"Yang kemarin nanya {nama} ready tidak, ini ready di Karawaci",
        f"Gamis {harga_txt} itu dapatnya kayak apa sih",
    ])
    st.subheader("1. Teks Cover Video")
    st.code(f"{nama} | {harga_txt} | Try On BB{bb}", language=None)

    st.subheader("2. Script Ngomong 30 Detik")
    st.write(f'"{hook}. Ini {nama} ya Bun, harga {harga_txt}. LD {ld}, panjang {pb}, aku BB {bb} masih longgar. Bahannya {bahan}. Ini detailnya aku zoom ya. Ready warna {warna} di butik Shanala Karawaci. Yang dekat boleh coba langsung ke toko, yang jauh klik keranjang kuning, aku kirim hari ini."')

    st.subheader("3. Caption Siap Copy")
    caption = f"""{nama} ✨
{harga_txt} | LD {ld} PB {pb}
Warna ready: {warna}
Bahan: {bahan}

📍 Shanala Boutique, Karawaci Tangerang
Bisa coba di toko / kirim se-Indonesia
Klik keranjang kuning buat checkout ya Bun 🛍️

#shellasaukia #gamisshellasaukia #gamispremium #shanala_boutique #butiktangerang #gamiskarawaci #dresspremium #gamislebaran"""
    st.code(caption, language=None)

    st.subheader("4. Judul Etalase")
    st.code(f"{nama} LD{ld} PB{pb} {warna} Original Ready Karawaci", language=None)

    st.subheader("5. Checklist Sebelum Post")
    st.write("☐ Video tegak, terang, kelihatan full badan")
    st.write("☐ Zoom detail payet / label SS / resleting")
    st.write("☐ Tempel keranjang kuning produk yang sama")
    st.write("☐ Cover pakai teks di nomor 1")
    st.write("☐ Pin komen: Bun TB BB berapa, aku bantu pilihin size")
