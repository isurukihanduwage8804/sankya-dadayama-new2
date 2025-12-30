import streamlit as st
import random

# Page Config
st.set_page_config(page_title="සංඛ්‍යා දඩයම", page_icon="🎯", layout="wide")

# CSS - පාවෙන පිළිතුරු වල ප්‍රමාණය කුඩා කර (100px) වර්ණ 4ක් ලබා දී ඇත
st.markdown("""
    <style>
    /* පාවෙන Animations 4 */
    @keyframes float1 { 0% {top: 25%; left: 15%;} 50% {top: 55%; left: 45%;} 100% {top: 25%; left: 15%;} }
    @keyframes float2 { 0% {top: 25%; left: 65%;} 50% {top: 75%; left: 25%;} 100% {top: 25%; left: 65%;} }
    @keyframes float3 { 0% {top: 65%; left: 15%;} 50% {top: 25%; left: 45%;} 100% {top: 65%; left: 15%;} }
    @keyframes float4 { 0% {top: 65%; left: 65%;} 50% {top: 35%; left: 85%;} 100% {top: 65%; left: 65%;} }

    /* බොත්තම් වල ප්‍රමාණය 100px දක්වා කුඩා කර ඇත */
    .stButton > button {
        position: fixed !important;
        width: 100px !important;
        height: 100px !important;
        border-radius: 50% !important;
        font-size: 30px !important;
        font-weight: bold !important;
        color: white !important;
        border: 4px solid white !important;
        box-shadow: 0 8px 15px rgba(0,0,0,0.3) !important;
        padding: 0 !important;
    }

    /* වර්ණ සහ Animations සම්බන්ධ කිරීම */
    .btn-1 > div > button { animation: float1 7s infinite linear !important; background-color: #FF5733 !important; }
    .btn-2 > div > button { animation: float2 9s infinite linear !important; background-color: #2ECC71 !important; }
    .btn-3 > div > button { animation: float3 8s infinite linear !important; background-color: #3498DB !important; }
    .btn-4 > div > button { animation: float4 10s infinite linear !important; background-color: #9B59B6 !important; }

    .q-text { 
        font-size: 55px !important; 
        font-weight: bold; 
        text-align: center; 
        color: #2c3e50; 
        padding: 15px; 
        background: #ffffffcc; 
        border-radius: 15px;
        margin-top: -20px;
    }
    </style>
""", unsafe_allow_html=True)

# ප්‍රශ්න සැකසීම (ගණිතය PDF එකේ ඇති එකතු කිරීම් ඇසුරෙන්)
def get_math_question():
    a = random.randint(1, 30)
    b = random.randint(1, 30)
    correct = a + b
    wrong = random.sample([i for i in range(2, 61) if i != correct], 3)
    options = [str(correct)] + [str(w) for w in wrong]
    random.shuffle(options)
    return {"q": f"{a} + {b} = ?", "options": options, "correct": str(correct)}

if 'score' not in st.session_state:
    st.session_state.score = 0
    st.session_state.q_idx = 0
    st.session_state.current_q = get_math_question()

# ප්‍රශ්නය සහ ලකුණු පෙන්වීම
st.markdown(f"<div class='q-text'>{st.session_state.current_q['q']}</div>", unsafe_allow_html=True)
st.write(f"### ⭐ ලකුණු: {st.session_state.score} | ප්‍රශ්නය: {st.session_state.q_idx + 1}/20")

if st.session_state.q_idx < 20:
    # පිළිතුරු 4 සඳහා Columns 4 ක්
    cols = st.columns(4)
    for i in range(4):
        val = st.session_state.current_q['options'][i]
        with cols[i]:
            # CSS පන්තිය හරහා වර්ණය සහ පාවෙන වේගය ලබා දෙයි
            st.markdown(f'<div class="btn-{i+1}">', unsafe_allow_html=True)
            if st.button(val, key=f"hunt_{st.session_state.q_idx}_{i}"):
                if val == st.session_state.current_q['correct']:
                    st.session_state.score += 10
                    st.toast("නිවැරදියි! +10", icon="🎉")
                else:
                    st.session_state.score -= 5
                    st.toast("වැරදියි! -5", icon="❌")
                
                # මීළඟ ප්‍රශ්නයට යෑම
                st.session_state.q_idx += 1
                if st.session_state.q_idx < 20:
                    st.session_state.current_q = get_math_question()
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
else:
    st.balloons()
    st.success("ක්‍රීඩාව අවසන්!")
    st.header(f"ඔබේ අවසන් ලකුණු ප්‍රමාණය: {st.session_state.score}")
    if st.button("නැවත ආරම්භ කරන්න"):
        st.session_state.score = 0
        st.session_state.q_idx = 0
        st.session_state.current_q = get_math_question()
        st.rerun()
