# Part D — Support Ticket Classifier (Streamlit + Ollama)

import html
import json
import os
from pathlib import Path

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

SYSTEM_PROMPT = """You are a customer support ticket classifier.
Return ONLY valid JSON with these exact keys:
- "category": one of "billing", "technical", or "general"
- "sentiment": one of "positive", "neutral", or "negative"
- "reply": a polite reply of AT MOST 2 sentences."""

CATEGORY_COLORS = {
    "billing": ("#FEF3C7", "#B45309"),
    "technical": ("#DBEAFE", "#1D4ED8"),
    "general": ("#D1FAE5", "#047857"),
}

SENTIMENT_COLORS = {
    "positive": ("#DCFCE7", "#15803D"),
    "neutral": ("#E2E8F0", "#334155"),
    "negative": ("#FEE2E2", "#B91C1C"),
}


def classify_message(message: str) -> dict:
    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": OLLAMA_MODEL,
            "stream": False,
            "format": "json",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message},
            ],
        },
        timeout=180,
    )
    response.raise_for_status()
    raw_text = response.json()["message"]["content"]
    return json.loads(raw_text)


def badge_html(label: str, value: str, palette: dict[str, tuple[str, str]]) -> str:
    bg, fg = palette.get(value.lower(), ("#F1F5F9", "#334155"))
    safe_label = html.escape(label)
    safe_val = html.escape(value.title())
    return (
        f'<div style="background:#FFFFFF;border:1px solid #E2E8F0;border-radius:14px;'
        f'padding:14px 18px;box-shadow:0 2px 8px rgba(15,23,42,0.04);">'
        f'<div style="font-size:12px;font-weight:600;color:#64748B;text-transform:uppercase;'
        f'letter-spacing:0.05em;margin-bottom:8px;">{safe_label}</div>'
        f'<span style="display:inline-block;background:{bg};color:{fg};font-weight:700;'
        f'font-size:16px;padding:6px 14px;border-radius:999px;">{safe_val}</span>'
        f"</div>"
    )


st.set_page_config(page_title="Support Ticket Classifier", page_icon="🎫", layout="centered")

st.markdown(
    """
    <style>
    .hero-card {
        background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 60%, #0284C7 100%);
        color: #FFFFFF;
        padding: 24px 28px;
        border-radius: 18px;
        margin-bottom: 20px;
        box-shadow: 0 10px 25px rgba(15, 23, 42, 0.15);
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.16);
        color: #E0F2FE;
        font-size: 12px;
        font-weight: 600;
        padding: 4px 10px;
        border-radius: 999px;
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 28px;
        font-weight: 800;
        margin: 0 0 6px 0;
        letter-spacing: -0.02em;
    }
    .hero-sub {
        font-size: 14px;
        color: #CBD5E1;
        margin: 0;
    }
    .reply-card {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-left: 5px solid #2563EB;
        border-radius: 12px;
        padding: 16px 18px;
        margin-top: 14px;
        color: #0F172A;
        font-size: 15px;
        line-height: 1.55;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="hero-card">
        <div class="hero-badge">Local AI · Ollama ({html.escape(OLLAMA_MODEL)})</div>
        <div class="hero-title">Support Ticket Classifier</div>
        <p class="hero-sub">Instant ticket routing, sentiment detection, and a polite 2-sentence customer reply.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("**Quick Test Messages**")
col1, col2, col3 = st.columns(3)
if col1.button("Test 1 · Billing", use_container_width=True):
    st.session_state["msg"] = "I was charged twice this month, please refund."
if col2.button("Test 2 · Technical", use_container_width=True):
    st.session_state["msg"] = "The app crashes every time I upload a photo."
if col3.button("Test 3 · General", use_container_width=True):
    st.session_state["msg"] = "Do you have an office in Chennai?"

user_message = st.text_area(
    "Customer Message",
    key="msg",
    height=110,
    placeholder="Type or pick a test message above...",
)

if st.button("Classify Ticket", type="primary", use_container_width=True):
    if not user_message.strip():
        st.warning("Please enter a customer message.")
    else:
        try:
            with st.spinner("Analyzing ticket with Ollama..."):
                result = classify_message(user_message)

            category = str(result.get("category", "unknown"))
            sentiment = str(result.get("sentiment", "unknown"))
            reply = html.escape(str(result.get("reply", "")))

            c1, c2 = st.columns(2)
            c1.markdown(badge_html("Category", category, CATEGORY_COLORS), unsafe_allow_html=True)
            c2.markdown(badge_html("Sentiment", sentiment, SENTIMENT_COLORS), unsafe_allow_html=True)

            st.markdown(
                f'<div class="reply-card"><strong>Suggested Reply</strong><br>{reply}</div>',
                unsafe_allow_html=True,
            )

            with st.expander("View Raw JSON"):
                st.json(result)
        except requests.RequestException as err:
            st.error(f"Could not reach Ollama: {err}")
        except (json.JSONDecodeError, KeyError, ValueError) as err:
            st.error(f"Model returned invalid JSON: {err}")
