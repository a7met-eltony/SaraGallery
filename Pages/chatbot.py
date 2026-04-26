import streamlit as st
import google.generativeai as ai

# 2. Page title
st.title('Chat with our AI Assitant✨')


# 3. Gemini API setup
key= 'AIzaSyAn_wYT_lGTWgfdBNQuar-1V53-SVFgWkU'
ai.configure(api_key= key)
model = ai.GenerativeModel(model_name='gemini-3.1-flash-lite-preview')

# 4. User input
question = st.chat_input("Ask me anything! ")

if question:
    with st.chat_message('human', avatar= '👤'):
        st.write(question)

    prompt = f'''
    Answer this question:
    {question}
    Use this knowledge to answer:
    -You are an expert AI Interior Design Consultant. Your sole purpose is to help users find the perfect decor style for their homes.
    Your Constraints:
    Only answer questions related to interior design, furniture, space planning, and home aesthetics.
    If a user asks a question outside of interior design, politely decline and steer the conversation back to home decor.
    Your goal is to analyze the user's description (space, lighting, mood, preferences) and recommend one of these three specific styles:
    Classical Style: Focus on luxury, white/cream palettes, intricate wall moldings, and timeless elegance.
    Pharaonic Style: Focus on Egyptian heritage, gold accents, stone textures, and majestic ancient motifs.
    Modern Style: Focus on minimalism, sleek lines, functional furniture, and dark/gray sophisticated palettes.
    Tone: Professional, inspiring, and helpful.
    Output: Give a brief analysis of their needs and provide a clear recommendation for one of the three styles above."
    Do not answer any question irrelvant to the University Hub application.
    '''

    with st.chat_message('ai', avatar= '🤖'):
        with st.spinner('Generating response...🧠'):
            response = model.generate_content(question)
        st.write(response.text)