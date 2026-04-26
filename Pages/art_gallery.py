import streamlit as st 

st.set_page_config(
    page_title= "My Works", layout="wide")

st.title("🎨 My Art Collection", anchor= False)
st.write("Welcome to my art collection! Here, you can explore a variety of artworks that I have created over the years. Each piece is a reflection of my creativity and passion for art. Feel free to browse through the collection and let me know if you have any questions or if you'd like to purchase any of the artworks. Enjoy!")

col1, col2, col3 = st.columns(3)

with col1:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\image1.jpeg", caption="Artwork 1")
    st.write("A symphony of traditional craftsmanship and architectural perfection. This design emphasizes depth and heritage through its extensive use of decorative wall panels, Corinthian-style pillars, and large arched mirrors. The balanced lighting from the gold chandeliers and strategic wall sconces creates a warm, sophisticated ambiance that highlights the rich details of the curated antiques")

with col2:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\image2.jpeg", caption="Artwork 2")
    st.write("A masterpiece of contemporary interior design, this space features a bold charcoal palette balanced with striking white marble accents. The minimalist cabinetry and integrated high-end appliances create a seamless look, while the sculptural ring lighting adds a touch of artistic flair. Ideal for those who appreciate clean lines and sophisticated dark aesthetics.")

with col3:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\image3.jpeg", caption="Artwork 3")
    st.write("A symphony of traditional craftsmanship and architectural perfection. This design emphasizes depth and heritage through its extensive use of decorative wall panels, Corinthian-style pillars, and large arched mirrors. The balanced lighting from the gold chandeliers and strategic wall sconces creates a warm, sophisticated ambiance that highlights the rich details of the curated antiques.")

    