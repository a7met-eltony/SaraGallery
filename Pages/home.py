import streamlit as st

st.title('Welcome to ***_Gallery_***',
        text_alignment='center', anchor= False)
st.markdown("Your Journey into the World of Art Begins Here",
              text_alignment='center')

st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\home_image.jpg",
        caption="Gallery - Where Art Meets Passion")

st.divider()

st.subheader("Discover, Create, and Connect with Art", anchor= False)
st.markdown("Explore digital art collections, share your own creations, and connect with a vibrant community of artists and art enthusiasts. Whether you're an emerging artist looking for exposure or an art lover seeking inspiration, SaraGallery is the perfect place to immerse yourself in the world of art.")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\pharaonic.jpeg",
                caption="Explore our project")
        st.subheader("pharaonic Project", anchor= False)
        st.write("My design for a villa in Pharaonic Style ✨\nInspired by the richness of ancient Egyptian architecture, this concept blends heritage with a modern vision to create a unique and timeless space. Visuals are AI-generated for conceptual presentation purposes..")
        if st.button("View Details", use_container_width=True):
            st.switch_page("Pages/art_gallery.py")

with col2:
    with st.container(border= True):
        st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\classic.jpeg",
                caption="Explore our project")
        st.subheader("Classical Room", anchor= False)
        st.write("This living room design is a masterclass in blending Classical grandeur with Modern sophistication. The project focuses on intricate architectural details, featuring refined wall moldings and ornate ceilings that provide a sense of depth and heritage.")        
        if st.button("View Details", use_container_width=True, key= 1):
            st.page_link("Pages/classical.py")

with col3:
    with st.container(border=True):
        st.subheader("✨ Need help?", anchor= False)
        st.write("contact us.")
        if st.button("Chat with me", use_container_width=True):
            st.switch_page("Pages/about_and_contact.py")

