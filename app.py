import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
import subprocess
import os
import json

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

# Sidebar
st.sidebar.title("⚙️ Settings")
cloud = st.sidebar.selectbox("Select Cloud Provider", ["AWS", "GCP", "Azure"])
if st.sidebar.button("🗑️ Clear Conversation"):
    st.session_state.messages = []
    st.rerun()

# Cost estimation
def estimate_cost(code):
    costs = {}
    if "aws_instance" in code: costs["EC2 Instance"] = "FREE (t2.micro free tier)"
    if "aws_s3_bucket" in code: costs["S3 Bucket"] = "FREE (5GB free tier)"
    if "aws_db_instance" in code: costs["RDS Database"] = "FREE (db.t3.micro free tier)"
    if "aws_lambda" in code: costs["Lambda"] = "FREE (1M requests free)"
    if "google_compute" in code: costs["GCP Compute"] = "FREE (e2-micro free tier)"
    if "azurerm_virtual_machine" in code: costs["Azure VM"] = "~$15/month"
    if not costs: costs["Resources"] = "Estimate not available"
    return costs

# Security check
def security_check(code):
    issues = []
    if 'acl = "public-read"' in code:
        issues.append("🔴 HIGH: S3 bucket is public — anyone can access!")
    if "0.0.0.0/0" in code:
        issues.append("🟡 MED: Open security group — restrict IP access")
    if "password" in code.lower() and "var." not in code:
        issues.append("🔴 HIGH: Hardcoded password detected!")
    if not issues:
        issues.append("🟢 All good — no major issues found!")
    return issues

def get_system_prompt(cloud_provider):
    return f"""You are an expert {cloud_provider} cloud engineer.
    Generate production-ready Terraform code for {cloud_provider}.
    Always follow best practices and free tier options where possible.
    Remember previous messages and build upon them.
    Return ONLY Terraform code with helpful comments."""

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show chat history
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.code(message.content, language="hcl")

# Chat input
user_input = st.chat_input("Describe your infrastructure...")

if user_input:
    st.session_state.messages.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.write(user_input)

    all_messages = [SystemMessage(content=get_system_prompt(cloud))] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner("🤖 Generating..."):
            response = llm.invoke(all_messages)
            generated_code = response.content
            st.code(generated_code, language="hcl")

            # Tabs for upgrades
            tab1, tab2, tab3 = st.tabs(["💰 Cost", "🔒 Security", "📥 Download"])

            with tab1:
                st.subheader("💰 Cost Estimation")
                costs = estimate_cost(generated_code)
                for resource, cost in costs.items():
                    st.success(f"**{resource}:** {cost}")
                st.info("💡 Using AWS Free Tier = ₹0/month for students!")

            with tab2:
                st.subheader("🔒 Security Scanner")
                issues = security_check(generated_code)
                for issue in issues:
                    if "🔴" in issue:
                        st.error(issue)
                    elif "🟡" in issue:
                        st.warning(issue)
                    else:
                        st.success(issue)

            with tab3:
                st.download_button(
                    label="📥 Download Terraform Code",
                    data=generated_code,
                    file_name="main.tf",
                    mime="text/plain"
                )

    st.session_state.messages.append(AIMessage(content=response.content))

st.markdown("---")
st.markdown("Built with ❤️ using Groq AI + Streamlit")

