import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Happy Birthday Sister 🎉", layout="centered")

# Page control
if "page" not in st.session_state:
    st.session_state.page = 1

# ---------- PAGE 1 ----------
if st.session_state.page == 1:

    st.markdown("<h1 style='text-align: center;'>🎂 Happy Birthday Dear Sister 💖</h1>", unsafe_allow_html=True)

    st.markdown("""
    ### 💌 Birthday Wishes
    Dear Sister,  
    Tu meri life da sab ton special hissa ae ❤️  
    Rabb kare tera har din khushi naal bhareya hove 😊  
    Tu hamesha hassdi reh te success paandi reh ✨  
    """)

    if st.button("Open Your Surprise 🎁"):
        st.balloons()
        st.session_state.page = 2

# ---------- PAGE 2 ----------
elif st.session_state.page == 2:

    html_code = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
    body {
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        background: #fce4ec;
    }

    .book {
        width: 300px;
        height: 400px;
        position: relative;
        perspective: 1500px;
    }

    .page {
        width: 100%;
        height: 100%;
        position: absolute;
        background: white;
        border-radius: 10px;
        transform-origin: left;
        transition: transform 1s;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        padding: 20px;
    }

    .page1 { z-index: 3; }
    .page2 { z-index: 2; }
    .page3 { z-index: 1; }

    .flipped {
        transform: rotateY(-180deg);
    }

    button {
        margin-top: 420px;
        padding: 10px 20px;
        border: none;
        background: pink;
        border-radius: 10px;
        cursor: pointer;
    }
    </style>
    </head>

    <body>

    <div class="book">
        <div class="page page1" id="p1">
            <h2>💖 Happy Birthday Sister 💖</h2>
            <p>Tu meri duniya da sab ton pyara hissa ae 😊</p>
        </div>

        <div class="page page2" id="p2">
            <h3>✨ Wishes For You ✨</h3>
            <p>Rabb kare tere sare sapne pure hon 🌸</p>
            <p>Tu hamesha khush reh 💖</p>
            <p>Tu meri strongest support ae ❤️</p>
        </div>

        <div class="page page3" id="p3">
            <h2>🙏 Thank You 💖</h2>
            <p>For being the best sister ever 😊</p>
        </div>
    </div>

    <div style="text-align:center;">
        <button onclick="nextPage()">Next ➡️</button>
    </div>

    <script>
    let current = 1;

    function nextPage() {
        if (current === 1) {
            document.getElementById("p1").classList.add("flipped");
            current++;
        } else if (current === 2) {
            document.getElementById("p2").classList.add("flipped");
            current++;
        }
    }
    </script>

    </body>
    </html>
    """

    components.html(html_code, height=600)
