# Futuristic Ultra-Animated AI Chatbot using Streamlit

import os
import re
import time
import streamlit as st
from dotenv import load_dotenv

from langchain_helper import (
    get_models,
    create_chain,
    ask
)

# Load API Key from .env
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

# Page Config
st.set_page_config(
    page_title="NEXUS AI • Groq Studio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# ULTRA-ANIMATED CSS ENGINE (Pure CSS + Zero Dependencies)
# ---------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Make main app container transparent so Aurora shines through */
[data-testid="stAppViewContainer"] {
    background: transparent !important;
}
[data-testid="stHeader"] {
    background: transparent !important;
}

/* ================= 1. LIVING AURORA BACKGROUND ================= */
.aurora-bg {
    position: fixed;
    inset: 0;
    z-index: -1;
    overflow: hidden;
    pointer-events: none;
}

.aurora-blob {
    position: absolute;
    border-radius: 50%;
    filter: blur(90px);
    opacity: 0.28;
    animation: drift 18s ease-in-out infinite alternate;
}

.blob-1 {
    width: 480px; height: 480px;
    background: radial-gradient(circle, #6366f1, transparent 70%);
    top: -120px; left: -100px;
    animation-duration: 16s;
}

.blob-2 {
    width: 520px; height: 520px;
    background: radial-gradient(circle, #ec4899, transparent 70%);
    bottom: -150px; right: -100px;
    animation-duration: 20s;
    animation-delay: -5s;
}

.blob-3 {
    width: 400px; height: 400px;
    background: radial-gradient(circle, #06b6d4, transparent 70%);
    top: 35%; left: 45%;
    animation-duration: 24s;
    animation-delay: -10s;
}

@keyframes drift {
    0%   { transform: translate(0px, 0px) scale(1); }
    50%  { transform: translate(60px, -45px) scale(1.15); }
    100% { transform: translate(-40px, 55px) scale(0.95); }
}

/* Floating Particles */
.particle {
    position: absolute;
    border-radius: 50%;
    background: rgba(168, 85, 247, 0.55);
    box-shadow: 0 0 12px rgba(6, 182, 212, 0.8);
    animation: floatParticle 12s linear infinite;
}
.p1 { width: 5px; height: 5px; left: 15%; top: 85%; animation-duration: 11s; }
.p2 { width: 7px; height: 7px; left: 38%; top: 92%; animation-duration: 15s; animation-delay: 2s; }
.p3 { width: 4px; height: 4px; left: 65%; top: 88%; animation-duration: 9s;  animation-delay: 4s; }
.p4 { width: 6px; height: 6px; left: 82%; top: 95%; animation-duration: 13s; animation-delay: 1s; }
.p5 { width: 5px; height: 5px; left: 50%; top: 90%; animation-duration: 17s; animation-delay: 6s; }

@keyframes floatParticle {
    0%   { transform: translateY(0) scale(1); opacity: 0; }
    20%  { opacity: 0.9; }
    80%  { opacity: 0.7; }
    100% { transform: translateY(-95vh) scale(0.3); opacity: 0; }
}

/* ================= 2. 3D PLASMA AI ORB + HEADER ================= */
.hero-header {
    display: flex;
    align-items: center;
    gap: 18px;
    margin-bottom: 0.4rem;
    animation: slideDown 0.6s cubic-bezier(0.22, 1, 0.36, 1);
}

@keyframes slideDown {
    from { opacity: 0; transform: translateY(-20px); }
    to   { opacity: 1; transform: translateY(0); }
}

.orb-container {
    position: relative;
    width: 58px;
    height: 58px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.orb-core {
    width: 30px;
    height: 30px;
    border-radius: 50%;
    background: radial-gradient(circle at 30% 30%, #22d3ee, #6366f1, #a855f7);
    box-shadow: 0 0 22px rgba(99, 102, 241, 0.85), 0 0 40px rgba(34, 211, 238, 0.5);
    animation: breatheOrb 3s ease-in-out infinite;
}

.orb-ring {
    position: absolute;
    inset: 0;
    border-radius: 50%;
    border: 2px solid transparent;
    border-top-color: #22d3ee;
    border-right-color: #a855f7;
    animation: spinRing 2.5s linear infinite;
}

.orb-ring-2 {
    position: absolute;
    inset: 6px;
    border-radius: 50%;
    border: 2px solid transparent;
    border-bottom-color: #ec4899;
    border-left-color: #6366f1;
    animation: spinRingReverse 3.5s linear infinite;
}

@keyframes breatheOrb {
    0%, 100% { transform: scale(0.92); box-shadow: 0 0 18px rgba(99, 102, 241, 0.8); }
    50%      { transform: scale(1.08); box-shadow: 0 0 32px rgba(34, 211, 238, 0.95); }
}
@keyframes spinRing {
    to { transform: rotate(360deg); }
}
@keyframes spinRingReverse {
    to { transform: rotate(-360deg); }
}

.nexus-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.35rem;
    font-weight: 700;
    margin: 0;
    line-height: 1.1;
    background: linear-gradient(90deg, #22d3ee, #818cf8, #e879f9, #22d3ee);
    background-size: 300% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: textShine 5s linear infinite;
}

@keyframes textShine {
    to { background-position: 300% center; }
}

/* ================= 3. FLOATING SHIMMER WELCOME CARD ================= */
.welcome-hero {
    position: relative;
    overflow: hidden;
    text-align: center;
    padding: 2.4rem 1.5rem;
    border-radius: 22px;
    background: rgba(99, 102, 241, 0.08);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(139, 92, 246, 0.35);
    box-shadow: 0 12px 40px rgba(99, 102, 241, 0.15);
    margin: 1.2rem 0 1.6rem 0;
    animation: floatHero 5s ease-in-out infinite;
}

/* Light Sweep Shimmer across card */
.welcome-hero::before {
    content: "";
    position: absolute;
    top: 0; left: -120%;
    width: 60%; height: 100%;
    background: linear-gradient(120deg, transparent, rgba(255, 255, 255, 0.16), transparent);
    transform: skewX(-25deg);
    animation: sweepLight 4.5s infinite;
}

@keyframes sweepLight {
    0%   { left: -120%; }
    45%  { left: 160%; }
    100% { left: 160%; }
}

@keyframes floatHero {
    0%, 100% { transform: translateY(0px); }
    50%      { transform: translateY(-7px); }
}

/* ================= 4. SPRING POP-IN CHAT BUBBLES ================= */
@keyframes springPop {
    0%   { opacity: 0; transform: translateY(22px) scale(0.95); }
    70%  { opacity: 1; transform: translateY(-3px) scale(1.01); }
    100% { opacity: 1; transform: translateY(0) scale(1); }
}

[data-testid="stChatMessage"] {
    animation: springPop 0.45s cubic-bezier(0.34, 1.56, 0.64, 1) forwards;
    border-radius: 16px !important;
    padding: 14px 18px !important;
    margin-bottom: 12px !important;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    background: rgba(120, 120, 180, 0.08) !important;
    border: 1px solid rgba(139, 92, 246, 0.22) !important;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.08);
    transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
}

[data-testid="stChatMessage"]:hover {
    transform: translateY(-2px);
    border-color: rgba(34, 211, 238, 0.55) !important;
    box-shadow: 0 10px 28px rgba(99, 102, 241, 0.18);
}

/* ================= 5. DANCING NEURAL EQUALIZER LOADER ================= */
.neural-loader {
    display: inline-flex;
    align-items: center;
    gap: 14px;
    padding: 10px 18px;
    border-radius: 14px;
    background: rgba(99, 102, 241, 0.12);
    border: 1px solid rgba(34, 211, 238, 0.35);
    margin: 6px 0;
}

.eq-bars {
    display: flex;
    align-items: center;
    gap: 4px;
    height: 22px;
}

.eq-bar {
    width: 4px;
    height: 8px;
    border-radius: 4px;
    background: linear-gradient(to top, #6366f1, #22d3ee);
    animation: eqDance 0.9s ease-in-out infinite;
}

.eq-bar:nth-child(1) { animation-delay: 0.0s; }
.eq-bar:nth-child(2) { animation-delay: 0.15s; }
.eq-bar:nth-child(3) { animation-delay: 0.3s; }
.eq-bar:nth-child(4) { animation-delay: 0.45s; }
.eq-bar:nth-child(5) { animation-delay: 0.6s; }

@keyframes eqDance {
    0%, 100% { height: 6px; opacity: 0.5; }
    50%      { height: 22px; opacity: 1; box-shadow: 0 0 8px #22d3ee; }
}

.thinking-text {
    font-size: 0.88rem;
    font-weight: 600;
    letter-spacing: 0.3px;
    background: linear-gradient(90deg, #22d3ee, #e879f9, #22d3ee);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: textShine 2s linear infinite;
}

/* ================= 6. NEON BUTTONS & STATUS BADGE ================= */
.stButton > button, .stDownloadButton > button {
    border-radius: 12px !important;
    border: 1px solid rgba(139, 92, 246, 0.35) !important;
    transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
    font-weight: 500 !important;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    transform: translateY(-3px) scale(1.02);
    border-color: #22d3ee !important;
    box-shadow: 0 8px 22px rgba(34, 211, 238, 0.28) !important;
}

.live-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 14px;
    border-radius: 999px;
    background: rgba(16, 185, 129, 0.12);
    border: 1px solid rgba(16, 185, 129, 0.4);
    font-size: 0.8rem;
    font-weight: 600;
    margin-bottom: 10px;
}

.live-dot {
    width: 9px; height: 9px;
    border-radius: 50%;
    background: #10b981;
    animation: pingPulse 1.8s infinite;
}

@keyframes pingPulse {
    0%   { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.8); }
    70%  { box-shadow: 0 0 0 9px rgba(16, 185, 129, 0); }
    100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
}

.history-pill {
    padding: 8px 11px;
    border-radius: 10px;
    background: rgba(99, 102, 241, 0.09);
    border-left: 3px solid #22d3ee;
    margin-bottom: 7px;
    font-size: 0.83rem;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    transition: transform 0.2s ease, background 0.2s ease;
}

.history-pill:hover {
    transform: translateX(4px);
    background: rgba(34, 211, 238, 0.14);
}

.meta-tag {
    display: inline-block;
    font-size: 0.74rem;
    opacity: 0.7;
    margin-top: 8px;
    padding: 2px 8px;
    border-radius: 6px;
    background: rgba(128, 128, 128, 0.12);
}
</style>

<!-- Inject Living Aurora & Particles Layer -->
<div class="aurora-bg">
    <div class="aurora-blob blob-1"></div>
    <div class="aurora-blob blob-2"></div>
    <div class="aurora-blob blob-3"></div>
    <div class="particle p1"></div>
    <div class="particle p2"></div>
    <div class="particle p3"></div>
    <div class="particle p4"></div>
    <div class="particle p5"></div>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# Helpers: Code-Safe Smooth Streaming & Export
# ---------------------------------------------------------
def stream_response(text: str, delay: float):
    """Streams words smoothly while preserving exact indentation & newlines."""
    if delay <= 0:
        yield text
        return

    tokens = re.split(r'(\s+)', text)
    for token in tokens:
        yield token
        if token.strip():
            time.sleep(delay)


def format_chat_export(messages):
    lines = ["# ⚡ NEXUS AI Chat Export\n"]
    for msg in messages:
        role = "🧑‍💻 You" if msg["role"] == "user" else "🤖 NEXUS AI"
        lines.append(f"### {role}\n{msg['content']}\n")
    return "\n---\n".join(lines)


# ---------------------------------------------------------
# Session State Init
# ---------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("## 🎛️ Control Center")

    # API Status
    if API_KEY:
        st.markdown(
            '<div class="live-badge"><span class="live-dot"></span> Groq Neural Link Active</div>',
            unsafe_allow_html=True
        )
    else:
        st.error("❌ GROQ_API_KEY missing in .env file!")
        st.stop()

    # Model Selector
    try:
        models = get_models(API_KEY)
        if not models:
            st.error("No models available.")
            st.stop()

        model = st.selectbox("🧠 Select Groq Model", models)
    except Exception as e:
        st.error(f"Connection Error: {e}")
        st.stop()

    # AI Personality / Mode Selector
    ai_mode = st.selectbox(
        "🎭 AI Mode",
        ["Default", "👨‍💻 Pro Coder", "🎓 Simple Teacher", "⚡ Short & Crisp"]
    )

    # Typing Speed Selector
    speed_choice = st.select_slider(
        "⌨️ Typing Animation",
        options=["Instant", "Fast", "Smooth"],
        value="Fast"
    )
    speed_map = {"Instant": 0.0, "Fast": 0.015, "Smooth": 0.035}
    typing_delay = speed_map[speed_choice]

    st.divider()

    # Action Buttons
    c1, c2 = st.columns(2)
    with c1:
        if st.button("✨ New Chat", use_container_width=True):
            st.session_state.pop("chain", None)
            st.session_state.messages = []
            st.toast("Fresh chat ready!", icon="⚡")
            st.rerun()
    with c2:
        if st.session_state.messages:
            st.download_button(
                "📥 Export",
                data=format_chat_export(st.session_state.messages),
                file_name="nexus_chat.md",
                mime="text/markdown",
                use_container_width=True
            )
        else:
            st.button("📥 Export", disabled=True, use_container_width=True)

    st.caption(f"💬 Messages: **{len(st.session_state.messages)}**")
    st.divider()

    # History
    st.markdown("### 🕘 Prompt History")
    user_msgs = [m for m in st.session_state.messages if m["role"] == "user"]
    if not user_msgs:
        st.caption("No prompts yet. Ask something!")
    else:
        for msg in reversed(user_msgs[-8:]):
            short = msg["content"][:36] + ("..." if len(msg["content"]) > 36 else "")
            st.markdown(f'<div class="history-pill">⚡ {short}</div>', unsafe_allow_html=True)


# ---------------------------------------------------------
# Chain Initialization / Model Switch
# ---------------------------------------------------------
if "chain" not in st.session_state or st.session_state.get("model") != model:
    prev_model = st.session_state.get("model")
    st.session_state.model = model
    st.session_state.chain = create_chain(API_KEY, model)
    st.session_state.messages = []
    if prev_model is not None:
        st.toast(f"Switched to {model}", icon="🧠")


# ---------------------------------------------------------
# Animated Header with 3D Plasma Orb
# ---------------------------------------------------------
st.markdown(f"""
<div class="hero-header">
    <div class="orb-container">
        <div class="orb-ring"></div>
        <div class="orb-ring-2"></div>
        <div class="orb-core"></div>
    </div>
    <div>
        <h1 class="nexus-title">NEXUS AI</h1>
        <div style="font-size: 0.9rem; opacity: 0.78;">
            ⚡ Powered by <b>LangChain</b> &amp; <b>Groq</b> &nbsp;•&nbsp; Model: <code>{model}</code>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# Welcome Hero Screen (Empty State)
# ---------------------------------------------------------
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-hero">
        <h2 style="margin-bottom: 0.4rem;">👋 Assalam-o-Alaikum! Main NEXUS AI hoon</h2>
        <p style="opacity: 0.85; margin: 0;">
            Koi bhi sawal poochein, code likhwayein, ya niche diye gaye smart cards try karein ✨
        </p>
    </div>
    """, unsafe_allow_html=True)

    prompts = [
        ("🐍 Python Magic", "Write a sleek Python script for a digital clock or countdown timer with clean comments."),
        ("🧠 AI Future", "Explain how modern AI agents work in easy Roman Urdu + English."),
        ("🚀 Business Idea", "Give me 3 profitable online AI side-hustle ideas I can start from home."),
        ("🎨 Creative Story", "Write a short, thrilling sci-fi story about an AI that wakes up in 2050.")
    ]

    cols = st.columns(4)
    for i, (btn_label, prompt_text) in enumerate(prompts):
        with cols[i]:
            if st.button(btn_label, use_container_width=True):
                st.session_state.pending_prompt = prompt_text
                st.rerun()


# ---------------------------------------------------------
# Render Chat History
# ---------------------------------------------------------
for message in st.session_state.messages:
    avatar = "🧑‍💻" if message["role"] == "user" else "⚡"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])
        if message.get("elapsed"):
            st.markdown(
                f'<span class="meta-tag">⚡ {message["elapsed"]}s • {message.get("mode", "Default")}</span>',
                unsafe_allow_html=True
            )


# ---------------------------------------------------------
# Chat Input & Response Generation
# ---------------------------------------------------------
question = st.chat_input("Ask NEXUS AI anything...")

if not question and st.session_state.pending_prompt:
    question = st.session_state.pending_prompt
    st.session_state.pending_prompt = None

if question:
    # Show User Message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(question)

    # Apply AI Mode Instruction cleanly
    mode_instructions = {
        "Default": "",
        "👨‍💻 Pro Coder": "Reply as a senior software engineer with clean, optimized code and brief explanations.",
        "🎓 Simple Teacher": "Explain like a friendly teacher using super simple words and real-life examples.",
        "⚡ Short & Crisp": "Be ultra-concise. Give direct, high-value bullet points only."
    }
    instruction = mode_instructions.get(ai_mode, "")
    final_prompt = f"[System Style: {instruction}]\n\n{question}" if instruction else question

    # Generate Assistant Response with Animated Equalizer
    with st.chat_message("assistant", avatar="⚡"):
        loader_box = st.empty()
        loader_box.markdown("""
        <div class="neural-loader">
            <div class="eq-bars">
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
                <div class="eq-bar"></div>
            </div>
            <span class="thinking-text">NEXUS Neural Engine Thinking...</span>
        </div>
        """, unsafe_allow_html=True)

        start_time = time.time()
        try:
            answer = ask(st.session_state.chain, final_prompt)
        except Exception as e:
            answer = f"❌ **Error:** {e}"

        elapsed = round(time.time() - start_time, 2)
        loader_box.empty()  # Remove equalizer smoothly

        # Stream Response
        st.write_stream(stream_response(answer, typing_delay))
        st.markdown(
            f'<span class="meta-tag">⚡ {elapsed}s • {ai_mode}</span>',
            unsafe_allow_html=True
        )

    # Save Assistant Message
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "elapsed": elapsed,
        "mode": ai_mode
    })