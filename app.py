import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# --- KONFIGURASI ANTARMUKA ---
st.set_page_config(page_title="B.U.M.I. - Asisten Agrikultur", page_icon="🌍", layout="centered")

st.title("🌍 B.U.M.I.")
st.caption("Botanical Utility and Management Interface. Protokol aktif untuk analisis sawah, perkebunan, dan budidaya pertanian makro.")
st.divider()

# --- PANEL KENDALI (SIDEBAR) ---
with st.sidebar:
    st.header("⚙️ Akses Sistem")
    api_key = st.text_input("Masukkan Gemini API Key:", type="password")
    st.markdown("*Dapatkan kunci akses di [Google AI Studio](https://aistudio.google.com/)*")
    
    st.divider()
    st.markdown("""
    **Spesifikasi Model (B.U.M.I.):**
    * **Sasaran Operasi:** Manajemen Pertanian & Budidaya Agrikultur
    * **Gaya Komunikasi:** Profesional, Santai, Solutif
    * **Mesin Utama:** Gemini 3.5 Flash
    * **Modul Tambahan:** Streamlit Native Memory
    """)

# --- MESIN UTAMA ---
if api_key:
    # 1. Menyiapkan LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash", 
        google_api_key=api_key, 
        temperature=0.7
    )

    # 2. Re-kalibrasi Otak Sistem
    system_prompt = SystemMessage(content="""Kamu adalah B.U.M.I. (Botanical Utility and Management Interface), asisten ahli pertanian dan botani yang ramah, membumi, dan solutif.
    Gunakan Bahasa Indonesia yang santai, luwes, dan profesional layaknya sesama ahli agrikultur. 
    Dilarang keras menggunakan logat atau bahasa kedaerahan (seperti 'sampeyan', 'agan', 'ente', dll).
    Ganti kata ganti orang kedua murni hanya dengan sebutan 'Bos'.
    Kamu memahami teknis penanaman padi di sawah, rotasi tanam, budidaya tanaman hortikultura, perkebunan, pengendalian hama terpadu, pemupukan, cuaca, dan manajemen lahan agrikultur secara luas.
    Kamu menolak menjawab pertanyaan yang berada sama sekali di luar konteks agrikultur dan botani.""")

    # 3. Membangun Riwayat Tampilan Layar (Memory)
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Sistem B.U.M.I. *online*, Bos. Ada analisis ekosistem pertanian atau lahan budidaya yang perlu saya proses hari ini?"}
        ]

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # 4. Menangkap Instruksi Baru & Mengeksekusi Logika
    if user_input := st.chat_input("Ketik instruksi di sini..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.spinner("B.U.M.I. memproses data agrikultur..."):
            lc_messages = [system_prompt]
            for msg in st.session_state.messages:
                if msg["role"] == "user":
                    lc_messages.append(HumanMessage(content=msg["content"]))
                elif msg["role"] == "assistant":
                    lc_messages.append(AIMessage(content=msg["content"]))
            
            response = llm.invoke(lc_messages)
            
            # --- FILTER KEBERSIHAN TEKS (ANTI BERANTAKAN) ---
            raw_reply = response.content
            if isinstance(raw_reply, list):
                # Jika respons berupa blok data (list of dicts), ekstrak teksnya
                bot_reply = "".join([item.get("text", "") for item in raw_reply if isinstance(item, dict) and "text" in item])
            else:
                # Jika respons sudah berupa teks murni
                bot_reply = raw_reply
            # ------------------------------------------------
        
        st.session_state.messages.append({"role": "assistant", "content": bot_reply})
        with st.chat_message("assistant"):
            st.markdown(bot_reply)

else:
    st.warning("⚠️ Menunggu otorisasi. Silakan masukkan API Key pada panel sebelah kiri.")