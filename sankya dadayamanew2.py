import streamlit as st
import random

# පිටුවේ සැකසුම්
st.set_page_config(page_title="සංඛ්‍යා දඩයම", page_icon="🎯", layout="wide")

# CSS - පාවෙන පිළිතුරු නිවැරදිව පෙන්වීමට
st.markdown("""
    <style>
    /* පසුබිම */
    .stApp { background-color: #f0f2f6; }

    /* පාවෙන Animations 4 */
    @keyframes float1 { 0% {top: 20%; left: 10%;} 50% {top: 50%; left: 30%;} 100% {top: 20%; left: 10%;} }
    @keyframes float2 { 0% {top: 20%; left: 60%;} 50% {top: 70%; left: 40%;} 100% {top: 20%; left: 60%;} }
    @keyframes float3 { 0% {top: 60%; left: 10%;} 50% {top: 30%; left: 50%;} 100% {top: 60%; left: 10%;} }
    @keyframes float4 { 0% {top: 60%; left: 60%;} 50% {top: 40%; left: 80%;} 100% {top: 60%; left: 60%;} }

    /* පාවෙන බොත්තම් වල පොදු ස්වරූපය */
    .float-btn {
        position: fixed;
        width: 100px;
        height: 100px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 30px;
        font-weight: bold;
        border: 4px solid white;
        box-shadow: 0 8px 15px rgba(0,0,0,0.3);
        z-index: 999;
        cursor: pointer;
        text-decoration: none;
    }

    /* වර්ණ සහ Animations */
    .btn-1 { animation: float1 6s infinite linear; background-color: #FF5733; }
    .btn-2 { animation: float2 8s infinite linear; background-color: #2ECC71; }
    .btn-3 { animation: float3 7s infinite linear; background-color: #3498DB; }
    .btn-4 { animation: float4 9s infinite linear; background-color: #9B59B6; }

    .q-text { 
        font-size: 50px; font-weight: bold; text-align: center; 
        color: #2c3e50; padding: 20px; background: white; 
        border-radius: 20px; margin-bottom: 20px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# ක්‍රීඩා දත්ත
def get_math_question():
    a = random.randint(1, 25)
    b = random.randint(1, 25)
    correct = a + b
    wrong = random.sample([i for i in range(2, 51) if i != correct], 3)
    options = [str(correct)] + [str(w) for w in wrong]
    random.shuffle(options)
    return {"q": f"{a} + {b} = ?", "options": options, "correct": str(correct)}

if 'score' not in st.session_state:
    st.session_state.score = 0
    st.session_state.q_idx = 0
    st.session_state.current_q = get_math_question()

# ප්‍රශ්නය පෙන්වීම
st.markdown(f"<div class='q-text'>{st.session_state.current_q['q']}</div>", unsafe_allow_html=True)
st.write(f"### ⭐ ලකුණු: {st.session_state.score} | ප්‍රශ්නය: {st.session_state.q_idx + 1}/20")

if st.session_state.q_idx < 20:
    # පිළිතුරු බොත්තම් 4 පෙන්වීම
    # Streamlit බොත්තම් වලට වඩා HTML බොත්තම් භාවිතා කිරීමෙන් පාවෙන ස්වභාවය වඩාත් හොඳින් ලැබේ
    for i in range(4):
        val = st.session_state.current_q['options'][i]
        # මෙහිදී අප Streamlit බොත්තමක් වෙනුවට HTML div එකක් භාවිතා කර එය click කිරීමට සලස්වමු
        if st.button(val, key=f"ans_{i}", help="මෙය ක්ලික් කරන්න"):
            if val == st.session_state.current_q['correct']:
                st.session_state.score += 10
                st.toast("නිවැරදියි! +10", icon="🎉")
            else:
                st.session_state.score -= 5
                st.toast("වැරදියි! -5", icon="❌")
            
            st.session_state.q_idx += 1
            if st.session_state.q_idx < 20:
                st.session_state.current_q = get_math_question()
            st.rerun()

    # CSS පන්ති මගින් පාවෙන රටාව ලබා දීම සඳහා හිස් div 4 ක්
    st.markdown(f"""
        <div class="float-btn btn-1" style="pointer-events: none;">{st.session_state.current_q['options'][0]}</div>
        <div class="float-btn btn-2" style="pointer-events: none;">{st.session_state.current_q['options'][1]}</div>
        <div class="float-btn btn-3" style="pointer-events: none;">{st.session_state.current_q['options'][2]}</div>
        <div class="float-btn btn-4" style="pointer-events: none;">{st.session_state.current_q['options'][3]}</div>
    """, unsafe_allow_html=True)
    
    st.info("ඉහත ඇති අංක 4 තිරයේ පාවෙමින් තිබේ. පහළ ඇති බොත්තම් වලින් නිවැරදි අංකය තෝරන්න.")

else:
    st.balloons()
    st.header(f"ක්‍රීඩාව අවසන්! ලකුණු: {st.session_state.score}")
    if st.button("නැවත ආරම්භ කරන්න"):
        st.session_state.score = 0
        st.session_state.q_idx = 0
        st.session_state.current_q = get_math_question()
        st.rerun()
