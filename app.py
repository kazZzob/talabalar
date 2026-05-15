import streamlit as st
import pandas as pd
import os

# Fayl nomi
DB_FILE = "talabalar_bazasi.csv"

# Sahifa sozlamalari
st.set_page_config(page_title="Talabalar Bazasi", layout="wide")

# Ma'lumotlarni yuklash funksiyasi
def load_data():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE)
    else:
        return pd.DataFrame(columns=["ID", "F.I.SH", "Fakultet", "Guruh", "Telefon"])

# Ma'lumotlarni saqlash funksiyasi
def save_data(df):
    df.to_csv(DB_FILE, index=False)

st.title("🗂 Talabalar ma'lumotlarini boshqarish tizimi")

# Ma'lumotlarni yuklab olamiz
df = load_data()

# Sidebar - Menyu
menu = ["Talaba qo'shish", "Ro'yxatni ko'rish va Tahrirlash"]
choice = st.sidebar.selectbox("Amalni tanlang:", menu)

if choice == "Talaba qo'shish":
    st.subheader("🆕 Yangi talaba qo'shish")
    with st.form("add_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            t_id = st.text_input("Talaba ID (masalan: 101):")
            ism = st.text_input("F.I.SH:")
        with col2:
            fakultet = st.selectbox("Fakultet:", ["Energetika", "Mashinasozlik", "IT", "Iqtisodiyot"])
            guruh = st.text_input("Guruh:")
        tel = st.text_input("Telefon raqami:")
        
        submit = st.form_submit_button("Saqlash")
        
        if submit:
            if t_id and ism:
                new_data = pd.DataFrame([[t_id, ism, fakultet, guruh, tel]], 
                                        columns=["ID", "F.I.SH", "Fakultet", "Guruh", "Telefon"])
                df = pd.concat([df, new_data], ignore_index=True)
                save_data(df)
                st.success(f"{ism} muvaffaqiyatli qo'shildi!")
            else:
                st.error("ID va Ism bo'sh bo'lmasligi kerak!")

elif choice == "Ro'yxatni ko'rish va Tahrirlash":
    st.subheader("📋 Talabalar ro'yxati")
    st.info("Jadval ichidagi katakchalarni to'g'ridan-to'g'ri o'zgartirishingiz mumkin.")

    if not df.empty:
        # st.data_editor orqali tahrirlash imkoniyati
        edited_df = st.data_editor(df, num_rows="dynamic", use_container_width=True)
        
        if st.button("O'zgarishlarni saqlash"):
            save_data(edited_df)
            st.success("Baza yangilandi!")
            st.balloons()
            
        # Qidiruv
        search = st.text_input("Ism bo'yicha qidirish:")
        if search:
            filtered_df = df[df['F.I.SH'].str.contains(search, case=False)]
            st.write(filtered_df)
    else:
        st.warning("Hozircha baza bo'sh.")
