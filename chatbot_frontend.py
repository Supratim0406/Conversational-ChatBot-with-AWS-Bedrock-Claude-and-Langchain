# ==============================
# Streamlit Bedrock Chatbot UI
# ==============================

# 1️⃣ Import libraries
import streamlit as st
import chatbot_backend as demo


# 2️⃣ Page title
st.title("Hi, This is Chatbot Robo 😎")


# 3️⃣ Initialize LLM + Memory + Conversation (ONLY ONCE)

if "conversation" not in st.session_state:

    llm = demo.create_llm()
    memory = demo.create_memory(llm)
    conversation = demo.create_conversation_chain(llm, memory)

    st.session_state.conversation = conversation


# 4️⃣ Initialize Chat History
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# 5️⃣ Render Previous Messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])


# 6️⃣ Chat Input Box
input_text = st.chat_input("Chat with Suprat's ChatBot here")

if input_text:

    # Show user message
    with st.chat_message("user"):
        st.markdown(input_text)

    st.session_state.chat_history.append(
        {"role": "user", "text": input_text}
    )

    # 7️⃣ Call Conversation Chain
    response = st.session_state.conversation.invoke(
        {"input": input_text}
    )

    chat_response = response["response"]

    # Show assistant reply
    with st.chat_message("assistant"):
        st.markdown(chat_response)

    st.session_state.chat_history.append(
        {"role": "assistant", "text": chat_response}
    )