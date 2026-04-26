import streamlit as st

st.title("Classical Art Room")
st.header("Welcome to the Classical Art Room 🎨", anchor= False)
st.write("This living room design is a masterclass in blending Classical grandeur with Modern sophistication. The project focuses on intricate architectural details, featuring refined wall moldings and ornate ceilings that provide a sense of depth and heritage. By utilizing a neutral, warm color palette, the space achieves an airy and welcoming atmosphere. The strategic use of gold accents and bespoke lighting fixtures highlights the rich textures and premium materials, creating a seamless flow between luxury and comfort. This design isn't just a room; it’s a statement of refined taste and functional artistry.")

col1, col2, col3 = st.columns(3)

with col1:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\classical1.jpeg",
            caption="Classical Room 1",
            use_column_width= True
            )
    st.write("")        
with col2:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\classical2.jpeg",
            caption="Classical Room 2",
            use_column_width= True
            )
with col3:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\classical3.jpeg",
            caption="Classical Room 3",
            use_column_width= True
            )