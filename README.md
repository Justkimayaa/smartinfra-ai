# 🏗️ SmartInfra AI

## 🏗️ Project Architecture

```
        User Input (Natural Language)
                    │
                    ▼
        ┌─────────────────────────┐
        │     Streamlit UI        │
        └─────────────────────────┘
                    │
                    ▼
        ┌─────────────────────────┐
        │     LangChain Layer     │
        └─────────────────────────┘
                    │
                    ▼
        ┌─────────────────────────┐
        │   Groq LLM (LLaMA 3)    │
        └─────────────────────────┘
                    │
                    ▼
        ┌─────────────────────────┐
        │ Terraform Code Generator│
        └─────────────────────────┘
                    │
     ┌──────────────┼──────────────┐
     ▼              ▼              ▼
┌──────────┐  ┌────────────┐  ┌────────────┐
│ Cost     │  │ Security   │  │ Diagram    │
│ Estimator│  │ Analyzer   │  │ Generator  │
└──────────┘  └────────────┘  └────────────┘
                    │
                    ▼
        ┌─────────────────────────┐
        │ Deployment (Terraform)  │
        └─────────────────────────┘
                    │
                    ▼
              AWS Infrastructure
```

---

## 📌 Overview

**SmartInfra AI** is an intelligent web application that converts plain English descriptions into **production-ready Terraform code** for AWS infrastructure.

It also provides:

* 💰 Cost estimation
* 🔒 Security analysis
* 🏗️ Architecture visualization
* 🚀 Deployment steps

This project combines **AI + Cloud + DevOps** to simplify infrastructure creation.

---

## ⚙️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **LLM:** Groq (LLaMA 3.3 70B)
* **Framework:** LangChain
* **Cloud:** AWS
* **IaC:** Terraform

---

## ✨ Features

### 🤖 AI Infrastructure Generator

Generate AWS infrastructure using simple prompts:

> "Create EC2 with S3 and RDS"

---

### 💰 Cost Estimation

* Estimates AWS resource costs
* Focuses on Free Tier usage

---

### 🔒 Security Analyzer

Detects:

* Hardcoded passwords
* Open security groups (0.0.0.0/0)
* Public S3 buckets
* Encryption issues

---

### 🏗️ Architecture Diagram

* Displays AWS resources in flow format
* Helps visualize system design

---

### 🚀 Deployment Guide

Step-by-step Terraform deployment instructions

---

### 📥 Download Feature

* Download generated Terraform code (`main.tf`)

---

## 📸 Demo

1. Enter your infrastructure requirement
2. AI generates Terraform code
3. View:

   * Cost 💰
   * Security 🔒
   * Diagram 🏗️
4. Deploy using Terraform

---

## 🔧 Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/smartinfra-ai.git
cd smartinfra-ai
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Add Environment Variables

Create `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

### 4️⃣ Run Application

```bash
streamlit run app.py
```

---

## 🚀 Deployment Steps (Terraform)

```bash
terraform init
terraform plan
terraform apply
```

---

## 🧠 How It Works

1. User enters natural language input
2. LangChain sends request to Groq LLM
3. LLM generates Terraform code
4. System analyzes:

   * Cost
   * Security
   * Architecture
5. User downloads & deploys

---

## 🎯 Use Cases

* Beginners learning AWS & Terraform
* DevOps automation
* Rapid prototyping of cloud infrastructure
* Educational projects

---

## 📌 Future Improvements

* 🔥 Auto-fix security issues
* 🔥 Multi-cloud support (Azure, GCP)
* 🔥 Real-time AWS deployment

---

## ⭐ Acknowledgements

* Groq AI
* LangChain
* Streamlit
* Terraform

---

## 📜 License

This project is for educational purposes.
