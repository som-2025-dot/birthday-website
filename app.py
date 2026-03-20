import streamlit as st
import os
from PIL import Image
import time

st.set_page_config(page_title="Happy Birthday ❤️", page_icon="🎂", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------- ROMANTIC BACKGROUND ----------
st.markdown("""
<style>

[data-testid="stAppViewContainer"] {
background: linear-gradient(135deg,#ff9a9e,#fad0c4,#fad0c4);
background-size: 400% 400%;
animation: gradientBG 15s ease infinite;
}

@keyframes gradientBG {
0% {background-position:0% 50%;}
50% {background-position:100% 50%;}
100% {background-position:0% 50%;}
}

.heart {
position: fixed;
top: -10px;
font-size: 24px;
animation: fall linear infinite;
}

@keyframes fall {
to {
transform: translateY(110vh);
}
}

</style>
""", unsafe_allow_html=True)

# Floating hearts
for i in range(25):
    st.markdown(
        f'<div class="heart" style="left:{i*4}%; animation-duration:{5+i%5}s">❤️</div>',
        unsafe_allow_html=True
    )

# ---------- TITLE ----------
st.title("🎂 Happy Birthday Kid ❤️")
st.write("Today is all about celebrating you ❤️")

# ---------- SIDEBAR ----------
menu = st.sidebar.radio(
"Navigate",
["Our Memories 📸","My Letter 💌","Reasons I Will Beat You 😤","Special Coupon 🎟️"]
)

# ---------- SLIDESHOW ----------
if menu == "Our Memories 📸":

    st.header("Our Beautiful Memories ❤️")

    image_folder = os.path.join(BASE_DIR, "images")
    files = os.listdir(image_folder)

    images = [f for f in files if f.lower().endswith((".jpg",".jpeg",".png"))]

    if len(images) == 0:
        st.write("No images found")
    else:
        placeholder = st.empty()

        while True:
            for img_file in images:
                img_path = os.path.join(image_folder, img_file)
                image = Image.open(img_path)

                with placeholder.container():
                    st.image(image, use_container_width=True)

                time.sleep(2)

# ---------- LETTER ----------
elif menu == "My Letter 💌":

    st.header("A Letter For You ❤️")

    st.markdown("""
Hello, birthday boy.  

By this point, you must be tired of reading all these letters and must be wondering,  
“kitni boring hai iske dimaag mei aur kuch unique nahi aata?”  
Well this time, its not handwritten so it should add as a bonus point hehe.  

Okay but this one, unlike previous ones, is a short letter and won’t take much time.  

Happy Birthday kid, many many happy returns of the day.  
I know it wasn’t the birthday you wished you would have, being so far away from home.  
But sometimes life is just like that, not the best.  
You gotta make do with what it gives.  

I am so glad you exist.  
A happier me came into existence because of your existence.  
So I couldn’t be more thankful for you.  

I hope all your wishes come true, that you achieve all your goals.  
And even if you don’t, it wasn’t the goal that would feel like one.  

You are meant for great things.  
You are a precious person.  
I hope you always remind yourself of that.  

Even when me or no one else is there to say it out loud for you.  

I am proud of you, Ayush. ❤️  

  
~Tunna 💌
""")

# ---------- FUNNY SECTION ----------
elif menu == "Reasons I Will Beat You 😤":

    st.header("Reasons I Will Beat You 😤")

    reasons = [
        "Because I CAN 😤",
        "I WILL 😤",
        "Meri marzi 😤",
        "Meri marzi se hi hoga 😤",
        "CHUP 😤"
    ]

    for r in reasons:
        st.write("👉", r)

# ---------- SPECIAL COUPON ----------
elif menu == "Special Coupon 🎟️":

    st.header("Special Coupon 🎟️")

    st.balloons()

    st.markdown("""
## 🎁 Your Special Gift

You can annoy me for 24 hours  
*(as if you needed permission)* 😤❤️
""")
