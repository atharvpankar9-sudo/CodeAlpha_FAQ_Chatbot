import streamlit as st
from faq_engine import FAQBot

st.set_page_config(page_title="FAQ Chatbot", page_icon="💬")
st.title("💬 FAQ Chatbot")
st.write("Ask a question about the sample Python learning topic.")

@st.cache_resource
def load_bot():
    return FAQBot("faqs.json")

bot = load_bot()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! Ask me something about Python basics, installation, or practice."}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Type your question...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    answer, score = bot.get_answer(question)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()

with st.expander("See the sample FAQ knowledge base"):
    for item in bot.faqs:
        st.markdown(f"**Q: {item['question']}**")
        st.write(f"A: {item['answer']}")
