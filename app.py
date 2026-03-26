import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="SmartInfra AI", page_icon="🏗️", layout="wide")
st.title("🏗️ SmartInfra AI")
st.subheader("Generate Cloud Infrastructure with Plain English")

@st.cache_resource
def load_llm():
    return ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.3-70b-versatile"
    )

llm = load_llm()

st.sidebar.title("⚙️ Settings")
cloud = st.sidebar.selectbox("Select Cloud Provider", ["AWS", "GCP", "Azure"])

if st.sidebar.button("🗑️ Clear Conversation"):
    st.session_state.messages = []
    st.rerun()

def get_system_prompt(cloud_provider):
    return f"""You are an expert {cloud_provider} cloud engineer.
    Generate production-ready Terraform code for {cloud_provider}.
    Always follow best practices and free tier options where possible.
    Remember previous messages and build upon them.
    Return ONLY Terraform code with helpful comments."""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.code(message.content, language="hcl")

user_input = st.chat_input("Describe your infrastructure...")

if user_input:
    st.session_state.messages.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.write(user_input)

    all_messages = [SystemMessage(content=get_system_prompt(cloud))] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner("🤖 Generating..."):
            response = llm.invoke(all_messages)
            st.code(response.content, language="hcl")
            st.download_button(
                label="📥 Download Code",
                data=response.content,
                file_name="main.tf",
                mime="text/plain"
            )

    st.session_state.messages.append(AIMessage(content=response.content))

st.markdown("---")
st.markdown("Built with ❤️ using Groq AI + Streamlit")