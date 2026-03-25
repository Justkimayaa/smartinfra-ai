import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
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
cloud = st.sidebar.selectbox(
    "Select Cloud Provider",
    ["AWS", "GCP", "Azure"]
)

def get_system_prompt(cloud_provider):
    return f"""You are an expert {cloud_provider} cloud engineer.
    Generate production-ready Terraform code for {cloud_provider}.
    Always follow best practices and free tier options where possible.
    Return ONLY Terraform code with helpful comments.
    No explanations outside the code."""

user_input = st.text_area(
    "💬 Describe your infrastructure:",
    placeholder="Example: Deploy a simple website on AWS using free tier",
    height=100
)

if st.button("🚀 Generate Infrastructure", type="primary"):
    if user_input:
        with st.spinner("🤖 AI is generating your infrastructure..."):
            messages = [
                SystemMessage(content=get_system_prompt(cloud)),
                HumanMessage(content=user_input)
            ]
            response = llm.invoke(messages)
            st.success("✅ Infrastructure Generated!")
            st.code(response.content, language="hcl")
            st.download_button(
                label="📥 Download Terraform Code",
                data=response.content,
                file_name="main.tf",
                mime="text/plain"
            )
    else:
        st.warning("Please describe your infrastructure first!")

st.markdown("---")
st.markdown("Built with ❤️ using Groq AI + Streamlit")