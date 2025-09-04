import streamlit as st
from PIL import Image

# App Title
st.set_page_config(page_title="FashionSense AI 👗", layout="wide")

st.title("👗 FashionSense AI")
st.write("Your smart fashion advisor — get outfit suggestions, event suitability checks, and matching color contrasts.")

# Sidebar Menu
st.sidebar.title("📌 Options")
option = st.sidebar.radio("Choose an action:", ["Style Guide", "Upload Dress", "Event Advice"])

# Style Guide Section
if option == "Style Guide":
    st.header("🌟 Fashion Styles")
    st.write("""
    Explore different fashion styles:
    - **Casual**: Relaxed outfits for daily wear.
    - **Formal**: Perfect for business meetings and interviews.
    - **Party**: Glam outfits with sparkle and bold colors.
    - **Traditional**: Ethnic wear suitable for cultural events.
    - **Streetwear**: Trendy, bold, and expressive style.
    """)

# Upload Dress Section
elif option == "Upload Dress":
    st.header("📸 Upload Your Dress")
    uploaded_file = st.file_uploader("Upload a dress image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Your Dress", use_column_width=True)
        st.success("✅ Dress uploaded successfully!")
        st.write("✨ Style tip: Try pairing with contrasting accessories for a balanced look.")

# Event Advice Section
elif option == "Event Advice":
    st.header("🎉 Event Suitability Check")
    event = st.selectbox("Choose your event", ["Wedding", "Party", "Business Meeting", "Casual Outing"])
    dress_color = st.text_input("Enter your dress color (e.g., Red, Black, White)")
    
    if st.button("Get Advice"):
        if event == "Wedding":
            st.write(f"👰 For a {event}, avoid pure white if you are a guest. Your {dress_color} dress is a great choice with gold accessories.")
        elif event == "Party":
            st.write(f"🎊 A {dress_color} dress is perfect for a party! Add sparkly shoes or a clutch for contrast.")
        elif event == "Business Meeting":
            st.write(f"💼 A {dress_color} outfit works best with neutral tones. Keep it professional with minimal accessories.")
        else:
            st.write(f"🌿 For a casual outing, your {dress_color} dress is stylish! Pair with sneakers or flats for comfort.")
