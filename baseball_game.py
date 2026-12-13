import streamlit as st
import random

st.set_page_config(page_title="숫자 야구 게임", page_icon="⚾", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background-image: linear-gradient(rgba(0, 0, 0, 0.65), rgba(0, 0, 0, 0.75)),
                          url("https://images.unsplash.com/photo-1508344928928-7165b67de128?auto=format&fit=crop&w=1600&q=80");
        background-size: cover;
        background-position: center;
        color: white;
    }
    .scoreboard {
        background-color: #111827;
        border: 4px solid #F59E0B;
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 0 20px rgba(245, 158, 11, 0.4);
        margin-bottom: 20px;
    }
    .log-card {
        background-color: rgba(31, 41, 55, 0.85);
        border-left: 5px solid #10B981;
        padding: 10px 15px;
        border-radius: 8px;
        margin-bottom: 8px;
        font-size: 18px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

def init_game():
    st.session_state.nums = random.sample(range(1, 10), 3)
    st.session_state.count = 0
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.last_strike = 0
    st.session_state.last_ball = 0

if "nums" not in st.session_state:
    init_game()

st.markdown("<h1 style='text-align: center; color: #FBBF24;'>🏟️ 잠실 숫자 야구 스타디움 ⚾</h1>", unsafe_allow_html=True)

s_lights = "🟡 " * st.session_state.last_strike + "⚫ " * (3 - st.session_state.last_strike)
b_lights = "🟢 " * st.session_state.last_ball + "⚫ " * (3 - st.session_state.last_ball)

st.markdown(
    f"""
    <div class="scoreboard">
        <div style="font-size: 20px; color: #9CA3AF; margin-bottom: 10px;">
            현재 이닝: <strong style="color: white;">{st.session_state.count}회</strong> / 9회
        </div>
        <div style="font-size: 28px; font-weight: bold; letter-spacing: 3px;">
            <span style="color: #FBBF24;">S</span> {s_lights} &nbsp;&nbsp;|&nbsp;&nbsp; 
            <span style="color: #34D399;">B</span> {b_lights}
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

if not st.session_state.game_over:
    with st.form(key="pitch_form", clear_on_submit=True):
        col1, col2 = st.columns([3, 1])
        with col1:
            question = st.text_input(
                "투구할 3자리 숫자 입력 (1~9, 중복 없이)",
                max_chars=3,
                placeholder="예: 123",
                label_visibility="collapsed"
            )
        with col2:
            submit_btn = st.form_submit_button("⚾ 투구하기", use_container_width=True)

        if submit_btn:
            if len(question) != 3 or not question.isdigit() or "0" in question or len(set(question)) != 3:
                st.warning("⚠️ 1부터 9까지 서로 다른 숫자 3자리를 정확히 입력해 주세요!")
            else:
                guess = list(map(int, question))
                st.session_state.count += 1

                strike = 0
                ball = 0
                for i in range(3):
                    if guess[i] == st.session_state.nums[i]:
                        strike += 1
                    elif guess[i] in st.session_state.nums:
                        ball += 1

                st.session_state.last_strike = strike
                st.session_state.last_ball = ball

                if strike == 3:
                    st.session_state.history.insert(0, f"🎉 [{st.session_state.count}회] {question} ➔ 홈런!! (3S 0B)")
                    st.session_state.game_over = True
                elif strike == 0 and ball == 0:
                    st.session_state.history.insert(0, f"💨 [{st.session_state.count}회] {question} ➔ 헛스윙 삼진 아웃! (낫싱)")
                else:
                    st.session_state.history.insert(0, f"⚾ [{st.session_state.count}회] {question} ➔ {strike}스트라이크 {ball}볼")

                if st.session_state.count >= 9 and not st.session_state.game_over:
                    st.session_state.game_over = True

                st.rerun()

if st.session_state.game_over:
    if st.session_state.last_strike == 3:
        st.balloons()
        st.success(f"🏆 쾅!! 담장을 넘어가는 끝내기 홈런!! ({st.session_state.count}회 만에 승리했습니다!)")
    else:
        ans = "".join(map(str, st.session_state.nums))
        st.error(f"😭 9회말 종료! 아쉽게 패배했습니다. (정답 투구: {ans})")

    if st.button("🔄 새 경기 시작하기", use_container_width=True):
        init_game()
        st.rerun()

if st.session_state.history:
    st.markdown("### 📋 실시간 경기 중계 기록")
    for record in st.session_state.history:
        st.markdown(f'<div class="log-card">{record}</div>', unsafe_allow_html=True)
