import streamlit as st
from streamlit_chat import message
from backend import process_user_input
def main():
    st.title("Chat with LangChain Graph")
    user_input = st.text_input("You: ", "")
    
    if user_input:
        # Here you would call your LangChain graph processing function
        response = process_user_input(user_input)
        message(response, is_user=False)
def process_user_input(user_input):
    # This function would contain the logic to process the user input
    # and interact with the LangChain graph. For now, we'll just return a placeholder response.
    return f"Processed response for: {user_input}"
def run_streamlit_app():
    main()