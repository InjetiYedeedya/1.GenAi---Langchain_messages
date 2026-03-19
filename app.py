import streamlit as st
from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI

# load variables from .env file
load_dotenv()

# set google api key from environment variable
os.environ['GOOGLE_API_KEY'] = os.getenv('gemini')

# set browser tab title and icon
st.set_page_config(page_title="Chat bot", page_icon="😎")


# check if conversation history exists in session
# session_state keeps data while the app is running
if 'conv' not in st.session_state:

    # list to store messages for display
    st.session_state['conv'] = []

    # list to store messages for model memory
    st.session_state['memory'] = []

    # system instruction given to model
    # tells the model how it should behave
    st.session_state['memory'].append(("system","act like a 5 years old child"))


# display all previous messages stored in session
# this recreates the chat history every time streamlit reruns
for msg in st.session_state['conv']:

    # create a chat bubble based on role
    # role can be user or ai
    with st.chat_message(msg["role"]):

        # show the message content
        st.write(msg["content"])


# input box for user to type message
prompt = st.chat_input("Type your message")


# this block runs when user sends a message
if prompt:

    # store user message in conversation history
    st.session_state['conv'].append({"role":"user","content":prompt})

    # store user message in memory for the model
    st.session_state['memory'].append(("user",prompt))


    # show the user message in chat interface
    with st.chat_message("user"):
        st.write(prompt)


    # create gemini model object
    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")


    # send full conversation memory to model
    # model generates response based on memory
    response = model.invoke(st.session_state['memory'])


    # display ai response in chat
    with st.chat_message("ai"):
        st.write(response.content)


    # save ai response in conversation history
    st.session_state['conv'].append({"role":"ai","content":response.content})

    # save ai response in model memory
    st.session_state['memory'].append(("ai",response.content))