import streamlit as st

#recall the pages
home_page = st.Page(
    page = "Pages/home.py",
    icon = "🏠",
    title = "Home page",
    default = True
)
signin_page = st.Page(
    page = "Pages/signin.py",
    icon = "🔐",
    title = "Sign In"
)
signup_page = st.Page(
    page = "Pages/signup.py",
    icon = "📝",
    title = "Sign Up"
)
artGallery_page = st.Page(
    page = "Pages/art_gallery.py",
    icon = "🖼️",
    title = "Art Gallery"
)
classical_room= st.Page(
    page= "Pages/classical.py",
    title= "Classical"
)
chatbot_page = st.Page(
    page= "Pages/chatbot.py",
    title= "Chatbot",
    icon= "💬"
)
about_and_contact_page = st.Page(
    page = "Pages/about_and_contact.py",
    icon = "ℹ️",
    title = "About & Contact"
)

#creating the navigation bar
all_pages = st.navigation([home_page, signin_page, signup_page, artGallery_page, chatbot_page, about_and_contact_page],
    position= "top"
)
#run the all pages
all_pages.run()


# st.title('welcome to :orange[***_SaraGallery_***]'
#         ,text_alignment='center')


# code = '''
# st.subheader("SaraGallery is a platform that allows artists to showcase their work and connect with art enthusiasts. It provides a space for artists to display their portfolios, share their creative process, and engage with a community of art lovers. Whether you're an emerging artist looking for exposure or an art enthusiast seeking inspiration, SaraGallery offers a vibrant and supportive environment for all things art.")
# st.success("enter")
# st.warning("leave")
# st.error("report issuse")
# '''
# st.code(body= code
#         , language= "c++" 
#         , line_numbers= True)

# #st.title("PizzaHub")

# st.header(":orange[**_SaraGallery_**] "
#         , text_alignment= "center")

# st.subheader("SaraGallery is a platform that allows artists to showcase their work and connect with art enthusiasts. It provides a space for artists to display their portfolios, share their creative process, and engage with a community of art lovers. Whether you're an emerging artist looking for exposure or an art enthusiast seeking inspiration, SaraGallery offers a vibrant and supportive environment for all things art.")

# #taking input

# quantity = st.number_input('enter your phone number'
#         , min_value= 0
#         , max_value=50)

# email = st.text_input('Enter your Email')
# password = st.text_input('Enter your password'
#         , type= 'password')

# st.success("enter")
# st.warning("leave")
# st.error("report issuse")
# st.writing("this is a simple text")

# st.markdown("this is a simple text")

