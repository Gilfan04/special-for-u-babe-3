import streamlit as st
import time

st.set_page_config(
    page_title="Happy Birthday 🎂",
    page_icon="🎂",
    layout="centered"
)

# ===== SESSION STATE =====
if "step" not in st.session_state:
    st.session_state.step = 0
# 0 = kue
# 1 = balon
# 2 = teks
# 3 = pilih perasaan
# 4 = love + akhir

# ===== STYLE =====
st.markdown("""
<style>
.stApp {
    background-color: #fff1ea;
}
.center {
    text-align: center;
}
.text {
    font-size: 18px;
    margin-top: 18px;
    white-space: pre-wrap;
}
.final {
    text-align: center;
    font-size: 20px;
    margin-top: 20px;
    opacity: 0.9;
}
</style>
""", unsafe_allow_html=True)

# ===== STEP 0: ANIMASI KUE =====
if st.session_state.step == 0:
    cake = st.empty()
    for size in range(60, 170, 12):
        cake.markdown(
            f"<div class='center' style='font-size:{size}px'>🎂</div>",
            unsafe_allow_html=True
        )
        time.sleep(0.25)

    time.sleep(1)
    st.session_state.step = 1
    st.rerun()

# ===== STEP 1: BALON =====
elif st.session_state.step == 1:
    st.markdown("<div class='center' style='font-size:120px'>🎂</div>", unsafe_allow_html=True)
    st.balloons()
    time.sleep(2)
    st.session_state.step = 2
    st.rerun()

# ===== STEP 2: TEKS UCAPAN ASLI =====
elif st.session_state.step == 2:
    st.markdown("<div class='center' style='font-size:120px'>🎂</div>", unsafe_allow_html=True)

    message = (
        "Halooo Nurul sayang cintaku duniakuuu...\n\n"
        "Selamat ulang tahun yaa cantik, aku sayaang banget sama kamu, aku harap apa yang kamu ingin capai segera kamu dapatkan. "
        "Terimakasih banyak ya sayang udah nemenin aku kurang lebih setengah tahun ini, aku harap kamu bakal terus sama aku kedepannya "
        "dan aku jadi orang yg nemenin kamu disaat kamu susah, senang, dan dikondisi apapun. "
        "Semoga kita saling tumbuh dan berkembang menjadi lebih baik ya sayangku. Aku janji aku bakal usahakan yang terbaik buat kamu sayang. "
        "Semangaat terus kuliahnya ya meski cape dan banyak tugas, jadiin aku tempat kamu cerita yang nyaman ya sayang. "
        "Jangan takut-takut terus buat masa depan kamu ya sayang, bagi cerita dan masa depan kamu sama aku biar kita bangun masa depan "
        "yang lebih cerah dan sukses ya sayang, makasii buat semuanya ya sayaang, wish u all the best<3\n\n"
        "Salam hangat,\n"
        "Gilfan"
    )

    box = st.empty()
    typed = ""

    for ch in message:
        typed += ch
        box.markdown(
            f"<div class='text'>{typed}</div>",
            unsafe_allow_html=True
        )
        time.sleep(0.045)

    st.session_state.step = 3
    st.rerun()

# ===== STEP 3: PILIH PERASAAN =====
elif st.session_state.step == 3:
    st.markdown("## 💕 Setelah baca ini, perasaan kamu gimana? 💕")

    choice = st.radio(
        "Pilih satu yaa 🤍",
        (
            "😊 Aku senyum",
            "🥹 Aku terharu",
            "❤️ Aku ngerasa disayang banget"
        )
    )

    if choice:
        st.session_state.step = 4
        st.rerun()

# ===== STEP 4: LOVE + SENTUHAN AKHIR =====
else:
    love = st.empty()
    for size in [90, 120, 150, 120, 150]:
        love.markdown(
            f"<div class='center' style='font-size:{size}px'>❤️</div>",
            unsafe_allow_html=True
        )
        time.sleep(0.5)

    st.markdown(
        "<div class='final'>aku selalu di sini buat kamu 🤍</div>",
        unsafe_allow_html=True
    )
