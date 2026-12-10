import streamlit as st
from groq import Groq

st.set_page_config(page_title="SafeGuard UG — AI Scam Shield", page_icon="🛡️", layout="centered")

st.title("🛡️ SafeGuard UG")
st.subheader("Multi-Agent Mobile Money & SMS Scam Shield")
st.write("Paste any suspicious SMS, WhatsApp forward, loan offer, or link below. Three specialized AI agents will analyze it in real time.")

api_key = st.sidebar.text_input("Enter Groq API Key (gsk_...)", type="password")
language = st.sidebar.selectbox("Advice Language", ["English", "Luganda + English Mix"])

def get_active_model(client):
    preferred = [
        "llama-3.3-70b-specdec",
        "meta-llama/llama-4-scout-17b-16e-instruct",
        "llama-3.1-8b-instant",
        "qwen/qwen3-32b",
    ]
    available = [m.id for m in client.models.list().data]
    for m in preferred:
        if m in available:
            return m
    for m in available:
        if "whisper" not in m and "guard" not in m and "tts" not in m:
            return m
    return "llama-3.1-8b-instant"

def ask_agent(client, model_id, system_role, user_prompt):
    response = client.chat.completions.create(
        model=model_id,
        messages=[
            {"role": "system", "content": system_role},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.4
    )
    return response.choices[0].message.content

sample_scam = (
    "CONFIRMED. You have received UGX 450,000 from 0772194821. "
    "Oops wrong number! Please refund UGX 400,000 quickly to 0789112233 before my sick child dies. Keep 50k."
)

message_input = st.text_area("Paste Suspicious Message or Link:", value=sample_scam, height=130)

if st.button("🔍 Run 3-Agent Security Scan", type="primary"):
    if not api_key:
        st.error("Please paste your Groq API Key in the left sidebar first.")
    elif not message_input.strip():
        st.warning("Please paste a message to analyze.")
    else:
        client = Groq(api_key=api_key)
        active_model = get_active_model(client)

        with st.status(f"Running Multi-Agent Analysis ({active_model})...", expanded=True) as status:
            st.write("🕵️ **Agent 1 (Forensic Inspector):** Scanning text patterns & social engineering...")
            agent1_res = ask_agent(
                client,
                active_model,
                "You are Agent 1: Forensic Scam Inspector specializing in Ugandan digital fraud (MTN MoMo, Airtel Money, fake NGO grants, fake job offers, phishing links).",
                f'Analyze this message and list 3-4 specific psychological triggers, formatting flaws, or impersonation tricks used in concise bullet points:\n"{message_input}"'
            )

            st.write("⚠️ **Agent 2 (Risk Verifier):** Calculating threat score & scam category...")
            agent2_res = ask_agent(
                client,
                active_model,
                "You are Agent 2: Fraud Risk Verifier.",
                f'Based on this message and Agent 1 findings, output:\n1. Threat Level: [CRITICAL / HIGH / MODERATE / SAFE]\n2. Scam Risk Score: [0-100]%\n3. Fraud Category\nMessage: "{message_input}"\nAgent 1 Findings: {agent1_res}'
            )

            st.write("🛡️ **Agent 3 (Protection Advisor):** Generating action plan & family alert...")
            agent3_res = ask_agent(
                client,
                active_model,
                f"You are Agent 3: Citizen Protection Advisor in Uganda. Respond in {language}.",
                f"Based on this risk report, give:\n1. Immediate Action Steps (what NOT to click/dial, how to verify via official MTN *165# or Airtel *185#).\n2. A short 2-sentence WhatsApp warning message to forward to family/friends.\nRisk Report: {agent2_res}"
            )

            status.update(label="✅ 3-Agent Scan Complete!", state="complete", expanded=False)

        col1, col2 = st.columns(2)
        with col1:
            st.info("### ⚠️ Agent 2: Risk Verdict\n" + agent2_res)
        with col2:
            st.warning("### 🕵️ Agent 1: Red Flags Found\n" + agent1_res)

        st.success("### 🛡️ Agent 3: What To Do Next\n" + agent3_res)
