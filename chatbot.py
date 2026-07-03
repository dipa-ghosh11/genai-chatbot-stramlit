from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# load env variables
load_dotenv()

# streamlit page setup
st.set_page_config(
    page_title="ChatBot",
    page_icon="🤖",
    layout="centered",
)

st.title("🤖 Generative AI ChatBot")

# initiate chat history
# chat_history=[]

# it only runs one when it started, if new questions not that time also
# session state is like a notebook, streamlit stores its variable

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# show chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# LLM initiate
llm=ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0
) 


user_prompt = st.chat_input("Enter your prompt here:")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})


    response=llm.invoke(
        input=[{"role":"system", "content":"You are a helpful assistant."},
               *st.session_state.chat_history
               ]
    )   

    assitant_response=response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assitant_response})

    with st.chat_message("assistant"):
        st.markdown(assitant_response)









# Flow of chatbot:
# 1. User enters a prompt in the chat input.
# 2. The prompt is displayed in the chat interface as a user message.
# 3. The prompt is appended to the chat history in the session state.
# 4. The LLM is invoked with the chat history and a system message.
# 5. The assistant's response is received and displayed in the chat interface.
