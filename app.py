import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="SmartInfra AI", page_icon="🏗️", layout="wide")
st.title("🏗️ SmartInfra AI")
st.subheader("Generate AWS Cloud Infrastructure with Plain English")

@st.cache_resource
def load_llm():
    return ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.3-70b-versatile"
    )

llm = load_llm()

# Sidebar
st.sidebar.title("⚙️ Settings")
st.sidebar.info("☁️ Cloud Provider: AWS")
if st.sidebar.button("🗑️ Clear Conversation"):
    st.session_state.messages = []
    st.rerun()

# Cost estimation
def estimate_cost(code):
    costs = {}
    if "aws_instance" in code:
        costs["EC2 Instance"] = "FREE (t2.micro free tier)"
    if "aws_s3_bucket" in code:
        costs["S3 Bucket"] = "FREE (5GB free tier)"
    if "aws_db_instance" in code:
        costs["RDS Database"] = "FREE (db.t3.micro free tier)"
    if "aws_lambda" in code:
        costs["Lambda"] = "FREE (1M requests free)"
    if "aws_vpc" in code:
        costs["VPC"] = "FREE"
    if "aws_alb" in code or "aws_lb" in code:
        costs["Load Balancer"] = "~$16/month"
    if not costs:
        costs["Resources"] = "Estimate not available"
    return costs

# Security check
def security_check(code):
    issues = []
    if 'acl = "public-read"' in code:
        issues.append("🔴 HIGH: S3 bucket is public — anyone can access!")
    if "0.0.0.0/0" in code:
        issues.append("🟡 MED: Open security group — restrict IP access!")
    if "password" in code.lower() and "var." not in code:
        issues.append("🔴 HIGH: Hardcoded password detected!")
    if "encrypted = false" in code:
        issues.append("🟡 MED: Encryption is disabled!")
    if not issues:
        issues.append("🟢 All good — no major issues found!")
    return issues

# Architecture diagram
def generate_diagram(code):
    resources = []
    if "aws_instance" in code:
        resources.append("💻 EC2 Instance")
    if "aws_s3_bucket" in code:
        resources.append("🪣 S3 Bucket")
    if "aws_db_instance" in code:
        resources.append("🗄️ RDS Database")
    if "aws_lambda" in code:
        resources.append("⚡ Lambda Function")
    if "aws_alb" in code or "aws_lb" in code:
        resources.append("⚖️ Load Balancer")
    if "aws_vpc" in code:
        resources.append("🔒 VPC Network")
    if "aws_cloudfront" in code:
        resources.append("🌐 CloudFront CDN")
    if not resources:
        resources.append("📦 AWS Resource")
    return resources

# Deploy steps
def get_deploy_steps():
    return [
        "1️⃣ Install AWS CLI: `pip install awscli`",
        "2️⃣ Configure AWS: `aws configure`",
        "3️⃣ Install Terraform: terraform.io/downloads",
        "4️⃣ Download the Terraform code below",
        "5️⃣ Run: `terraform init`",
        "6️⃣ Run: `terraform plan`",
        "7️⃣ Run: `terraform apply`",
        "✅ Infrastructure deployed on AWS!"
    ]

# System prompt
def get_system_prompt():
    return """You are an expert AWS cloud engineer.
    Generate production-ready Terraform code for AWS.
    Always follow AWS best practices.
    Always use free tier options where possible.
    Remember previous messages and build upon them.
    Return ONLY Terraform code with helpful comments.
    No explanations outside the code."""

# Initialize chat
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
user_input = st.chat_input("Describe your AWS infrastructure...")

if user_input:
    st.session_state.messages.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.write(user_input)

    all_messages = [SystemMessage(content=get_system_prompt())] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner("🤖 Generating AWS Infrastructure..."):
            response = llm.invoke(all_messages)
            generated_code = response.content
            st.code(generated_code, language="hcl")

            # 5 Tabs
            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "💰 Cost",
                "🔒 Security",
                "🏗️ Diagram",
                "🚀 Deploy",
                "📥 Download"
            ])

            with tab1:
                st.subheader("💰 AWS Cost Estimation")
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
                st.subheader("🏗️ AWS Architecture Diagram")
                resources = generate_diagram(generated_code)
                st.markdown("### Your AWS Infrastructure:")
                cols = st.columns(len(resources))
                for i, resource in enumerate(resources):
                    with cols[i]:
                        st.info(resource)
                st.markdown("### Flow:")
                flow = " → ".join(resources)
                st.markdown(f"🌐 Internet → {flow}")

            with tab4:
                st.subheader("🚀 Deploy to AWS")
                st.warning("⚠️ Review code carefully before deploying!")
                steps = get_deploy_steps()
                for step in steps:
                    st.markdown(step)
                st.success("💡 Download code first then follow steps above!")

            with tab5:
                st.subheader("📥 Download Code")
                st.download_button(
                    label="📥 Download Terraform Code",
                    data=generated_code,
                    file_name="main.tf",
                    mime="text/plain"
                )

    st.session_state.messages.append(AIMessage(content=response.content))

st.markdown("---")
st.markdown("Built with Groq AI + Streamlit | AWS Only")
