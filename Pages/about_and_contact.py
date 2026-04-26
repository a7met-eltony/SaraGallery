import streamlit as st

st.header("Gallery", anchor= False)
st.write("---")
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\logo.png", caption="Lead Designer")

with col2:
    st.header("About Me")
    st.write(
        """
        I am a dedicated Interior Designer with a focus on creating harmonious and 
        sustainable environments. My approach integrates:
        
        * **Spatial Planning:** Maximizing every square inch.
        * **Bespoke Furniture:** Tailored pieces for unique needs.
        * **Lighting Design:** Setting the perfect mood for every room.
        
        Whether it's a cozy apartment or a luxury office, my goal is to deliver 
        designs that inspire.
        """
    )

# --- Portfolio / Gallery Preview ---
st.write("---")
st.header("Latest Projects")
pic1, pic2, pic3 = st.columns(3)

with pic1:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\modern_room.jpeg", caption="Modern Living Room")
with pic2:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\pharaonic_room.jpeg", caption="Minimalist Kitchen")
with pic3:
    st.image("C:\\Users\\pc\\Desktop\\Code Camp\\images\\classic_room1.jpeg", caption="Luxury Bedroom")

# --- Contact Section ---
st.write("---")
st.header("📫 Get In Touch")

contact_form = """
<form action="https://formsubmit.co/YOUR_EMAIL@EMAIL.COM" method="POST">
     <input type="text" name="name" placeholder="Your Name" required style="width: 100%; padding: 10px; margin: 10px 0;">
     <input type="email" name="email" placeholder="Your Email" required style="width: 100%; padding: 10px; margin: 10px 0;">
     <textarea name="message" placeholder="Your Message Here" style="width: 100%; padding: 10px; margin: 10px 0;"></textarea>
     <button type="submit" style="background-color: #ff4b4b; color: white; border: none; padding: 10px 20px; cursor: pointer;">Send Message</button>
</form>
"""

st.markdown(contact_form, unsafe_allow_html=True)

# --- Social Media Buttons ---
st.write("---")
st.write("Find me on:")
st.write("[LinkedIn](https://linkedin.com) | [Instagram](https://instagram.com) | [Behance](https://behance.net)")