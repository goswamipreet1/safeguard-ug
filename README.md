🛡️ SafeGuard UG — Multi-Agent Mobile Money & SMS Scam Shield

Built by Preet Goswami | Agent Stack 48 Hackathon Entry

Overview

SafeGuard UG is a real-time multi-agent AI security tool designed to protect everyday Mobile Money (MTN MoMo & Airtel Money) users in Uganda and East Africa from SMS fraud, fake reversal scams, and phishing links.

Multi-Agent Architecture

Instead of a single generic prompt, SafeGuard UG coordinates three specialized AI agents powered by Groq (Llama-3 / Qwen):
1. 🕵️ Agent 1 — Forensic Pattern Inspector: Detects Ugandan mobile money spoofing formats, urgent emotional manipulation, and social engineering tactics.
2. ⚠️ Agent 2 — Fraud Risk Verifier: Evaluates Agent 1's findings to assign a Threat Level (CRITICAL, HIGH, MODERATE, SAFE), a 0–100% Scam Risk Score, and a fraud category.
3. 🛡️ Agent 3 — Citizen Protection Advisor: Delivers immediate safety actions in English or Luganda + English Mix, plus a ready-to-forward WhatsApp family warning.

Run Locally

bash
pip install -r requirements.txt
streamlit run app.py
Use code with caution.
