import streamlit as st
import time
from src.agents.agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

# ══════════════════════════════════════════════════════════════════════════
# PAGE CONFIG
# ══════════════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="Multi-Agent Research Assistant | Syed Talha Ali Shah",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════════════════
# THEMES
# ══════════════════════════════════════════════════════════════════════════
THEMES = {
    "🌊 Aurora": dict(
        bg="#07111f", bg2="#0a1729",
        a1="#38bdf8", a2="#8b5cf6", a3="#22c55e",
        glow1="rgba(56,189,248,0.15)", glow2="rgba(139,92,246,0.15)", glow3="rgba(34,197,94,0.08)",
    ),
    "🌅 Sunset Blaze": dict(
        bg="#1a0e0a", bg2="#22120c",
        a1="#fb923c", a2="#f43f5e", a3="#facc15",
        glow1="rgba(251,146,60,0.15)", glow2="rgba(244,63,94,0.15)", glow3="rgba(250,204,21,0.08)",
    ),
    "🌲 Forest Pulse": dict(
        bg="#08140f", bg2="#0b1c15",
        a1="#34d399", a2="#facc15", a3="#38bdf8",
        glow1="rgba(52,211,153,0.15)", glow2="rgba(250,204,21,0.10)", glow3="rgba(56,189,248,0.08)",
    ),
    "⚡ Cyberpunk Neon": dict(
        bg="#0b0014", bg2="#12001f",
        a1="#f0abfc", a2="#22d3ee", a3="#facc15",
        glow1="rgba(240,171,252,0.15)", glow2="rgba(34,211,238,0.15)", glow3="rgba(250,204,21,0.08)",
    ),
    "👑 Royal Gold": dict(
        bg="#0e0a1a", bg2="#150f26",
        a1="#eab308", a2="#a855f7", a3="#22c55e",
        glow1="rgba(234,179,8,0.15)", glow2="rgba(168,85,247,0.15)", glow3="rgba(34,197,94,0.08)",
    ),
    "🎨 Custom": None,
}

# ══════════════════════════════════════════════════════════════════════════
# LANGUAGES
# ══════════════════════════════════════════════════════════════════════════
LANGUAGES = {
    "🇬🇧 English": "en",
    "🇵🇰 اردو": "ur",
    "🇪🇸 Español": "es",
    "🇫🇷 Français": "fr",
    "🇸🇦 العربية": "ar",
    "🇨🇳 中文": "zh",
}

RTL_LANGS = {"ur", "ar"}

TEXT = {
    "en": dict(
        eyebrow="Multi-Agent AI System",
        title_main="Research",
        title_accent="Agent",
        subtitle="Four specialized AI agents collaborate — searching, scraping, writing, and critiquing — to deliver a polished research report on any topic.",
        chip_dev="👨‍💻 Developer: Syed Talha Ali Shah",
        chip_degree="🎓 Computer System Engineering",
        chip_stack="⚙️ LangChain · Streamlit",
        input_label="Research Topic",
        input_placeholder="e.g. Roadmap for AGI development in next 5 years",
        run_button="⚡ Run Research Pipeline",
        try_label="TRY →",
        pipeline_heading="Pipeline Status",
        step1_title="Search Agent",
        step1_desc="Gathers recent web information",
        step2_title="Reader Agent",
        step2_desc="Scrapes & extracts deep content",
        step3_title="Writer Chain",
        step3_desc="Drafts the full research report",
        step4_title="Critic Chain",
        step4_desc="Reviews & scores the report",
        status_waiting="WAITING",
        status_running="● RUNNING",
        status_done="✓ DONE",
        warning_empty="Please enter a research topic first.",
        results_heading="Research Results",
        search_expander="🔍 View Raw Search Results",
        reader_expander="📄 View Scraped Content",
        search_panel_title="Search Agent Output",
        reader_panel_title="Reader Agent Output",
        report_label="📝 Final Research Report",
        download_label="⬇ Download Report (.md)",
        critic_label="🧐 Critic Feedback",
        footer_role="Developer · Computer System Engineering",
        footer_notice="Designed & Built by Syed Talha Ali Shah",
        settings_heading="⚙️ Appearance",
        theme_label="Theme",
        language_label="Language",
        custom_colors_label="Custom Palette",
        color_bg_label="Background",
        color_a1_label="Primary Accent",
        color_a2_label="Secondary Accent",
        color_a3_label="Success / Done Accent",
        spinner_search="🔍 Search Agent is scouring the web...",
        spinner_reader="📄 Reader Agent is extracting deep insights...",
        spinner_writer="✍️ Writer Agent is drafting the report...",
        spinner_critic="🧐 Critic Agent is reviewing for quality...",
    ),

    "ur": dict(
        eyebrow="ملٹی ایجنٹ اے آئی سسٹم",
        title_main="ریسرچر",
        title_accent="ایجنٹ",
        subtitle="چار مخصوص اے آئی ایجنٹس مل کر — تلاش، اسکریپنگ، تحریر اور جائزہ — کے ذریعے کسی بھی موضوع پر ایک مکمل ریسرچ رپورٹ تیار کرتے ہیں۔",
        chip_dev="👨‍💻 ڈویلپر: سید طلحہ علی شاہ",
        chip_degree="🎓 کمپیوٹر سسٹم انجینئرنگ",
        chip_stack="⚙️ LangChain · Streamlit",
        input_label="ریسرچ موضوع",
        input_placeholder="مثال: اگلے 5 سالوں میں AGI کی ترقی کا روڈ میپ",
        run_button="⚡ ریسرچ پائپ لائن چلائیں",
        try_label="آزمائیں ←",
        pipeline_heading="پائپ لائن",
        step1_title="سرچ ایجنٹ",
        step1_desc="حالیہ ویب معلومات اکٹھی کرتا ہے",
        step2_title="ریڈر ایجنٹ",
        step2_desc="گہرا مواد نکالتا ہے",
        step3_title="رائٹر چین",
        step3_desc="مکمل ریسرچ رپورٹ لکھتا ہے",
        step4_title="کریٹک چین",
        step4_desc="رپورٹ کا جائزہ لیتا اور اسکور دیتا ہے",
        status_waiting="انتظار",
        status_running="● جاری",
        status_done="✓ مکمل",
        warning_empty="براہ کرم پہلے ایک موضوع درج کریں۔",
        results_heading="نتائج",
        search_expander="🔍 سرچ نتائج (خام)",
        reader_expander="📄 اسکریپ شدہ مواد (خام)",
        search_panel_title="سرچ ایجنٹ آؤٹ پٹ",
        reader_panel_title="ریڈر ایجنٹ آؤٹ پٹ",
        report_label="📝 حتمی ریسرچ رپورٹ",
        download_label="⬇ رپورٹ ڈاؤن لوڈ کریں (.md)",
        critic_label="🧐 نقاد کی رائے",
        footer_role="ڈویلپر · کمپیوٹر سسٹم انجینئرنگ",
        footer_notice="سید طلحہ علی شاہ کی جانب سے ڈیزائن اور تیار کردہ",
        settings_heading="⚙️ ظاہری شکل",
        theme_label="تھیم",
        language_label="زبان",
        custom_colors_label="اپنی مرضی کا پیلیٹ",
        color_bg_label="پس منظر",
        color_a1_label="بنیادی رنگ",
        color_a2_label="ثانوی رنگ",
        color_a3_label="کامیابی کا رنگ",
        spinner_search="🔍 سرچ ایجنٹ کام کر رہا ہے…",
        spinner_reader="📄 ریڈر ایجنٹ مواد اکٹھا کر رہا ہے…",
        spinner_writer="✍️ رائٹر رپورٹ لکھ رہا ہے…",
        spinner_critic="🧐 کریٹک جائزہ لے رہا ہے…",
    ),
}

# If the user selects a language not fully implemented above, default back to English for safety
for lang in LANGUAGES.values():
    if lang not in TEXT:
        TEXT[lang] = TEXT["en"]

EXAMPLES = [
    "Future of LLMs in Tech Industry",
    "Latest AI Agent Architectures in 2026",
    "Roadmap for AGI development in the next 5 years",
]

# ══════════════════════════════════════════════════════════════════════════
# SESSION STATE
# ══════════════════════════════════════════════════════════════════════════
defaults = {
    "results": {},
    "running": False,
    "done": False,
    "theme_choice": "🌊 Aurora",
    "lang_choice": "🇬🇧 English",
    "custom_bg": "#0a0f1a",
    "custom_a1": "#38bdf8",
    "custom_a2": "#8b5cf6",
    "custom_a3": "#22c55e",
}

for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ══════════════════════════════════════════════════════════════════════════
# SIDEBAR — APPEARANCE SETTINGS
# ══════════════════════════════════════════════════════════════════════════
lang_code = LANGUAGES.get(st.session_state.lang_choice, "en")
T = TEXT[lang_code]

with st.sidebar:
    st.markdown(f"### {T['settings_heading']}")

    theme_choice = st.selectbox(
        T["theme_label"],
        list(THEMES.keys()),
        index=list(THEMES.keys()).index(st.session_state.theme_choice),
        key="theme_choice",
    )

    if THEMES[theme_choice] is None:
        st.caption(T["custom_colors_label"])

        c1, c2 = st.columns(2)

        with c1:
            st.session_state.custom_bg = st.color_picker(
                T["color_bg_label"],
                st.session_state.custom_bg
            )
            st.session_state.custom_a2 = st.color_picker(
                T["color_a2_label"],
                st.session_state.custom_a2
            )

        with c2:
            st.session_state.custom_a1 = st.color_picker(
                T["color_a1_label"],
                st.session_state.custom_a1
            )
            st.session_state.custom_a3 = st.color_picker(
                T["color_a3_label"],
                st.session_state.custom_a3
            )

        theme = dict(
            bg=st.session_state.custom_bg,
            bg2=st.session_state.custom_bg,
            a1=st.session_state.custom_a1,
            a2=st.session_state.custom_a2,
            a3=st.session_state.custom_a3,
            glow1="rgba(255,255,255,0.10)",
            glow2="rgba(255,255,255,0.08)",
            glow3="rgba(255,255,255,0.05)",
        )

    else:
        theme = THEMES[theme_choice]

    st.markdown("---")

    lang_choice = st.selectbox(
        T["language_label"],
        list(LANGUAGES.keys()),
        index=list(LANGUAGES.keys()).index(st.session_state.lang_choice),
        key="lang_choice",
    )

lang_code = LANGUAGES[st.session_state.lang_choice]
T = TEXT[lang_code]
is_rtl = lang_code in RTL_LANGS
dir_attr = "rtl" if is_rtl else "ltr"
text_align = "right" if is_rtl else "left"

# ══════════════════════════════════════════════════════════════════════════
# DYNAMIC CSS
# ══════════════════════════════════════════════════════════════════════════
CSS = """
<style>

@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

@import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;700&family=Noto+Naskh+Arabic:wght@400;700&family=Noto+Sans+SC:wght@400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: #edf3ff;
}

/* Dynamic Background */
.stApp {
    background: %%BG%%;
    background-image:
        radial-gradient(circle at 15% 20%, %%GLOW1%%, transparent 40%),
        radial-gradient(circle at 85% 80%, %%GLOW2%%, transparent 40%),
        radial-gradient(circle at 50% 50%, %%GLOW3%%, transparent 50%),
        linear-gradient(180deg, %%BG%% 0%, %%BG2%% 100%);
    background-attachment: fixed;
    background-size: 100% 100%;
}

/* Fix Sidebar Arrow Hiding Bug */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    background: transparent !important;
}

.block-container {
    padding: 2rem 3rem 4rem;
    max-width: 1200px;
}

/* Sidebar Styling */
section[data-testid="stSidebar"] {
    background: rgba(0,0,0,0.2) !important;
    backdrop-filter: blur(10px);
    border-right: 1px solid rgba(255,255,255,0.05);
}

/* Floating Dev Badge */
.dev-badge {
    position: fixed;
    top: 60px;
    right: 22px;
    z-index: 999;
    background: rgba(15, 20, 30, 0.6);
    border: 1px solid %%A1_35%%;
    border-radius: 999px;
    padding: 0.5rem 1.2rem;
    backdrop-filter: blur(16px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
    display: flex;
    align-items: center;
    gap: 0.6rem;
    animation: floatIn 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.dev-badge .dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: %%A3%%;
    box-shadow: 0 0 10px %%A3%%;
    animation: pulseDot 2s infinite;
}

.dev-badge span.name {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.85rem;
    background: linear-gradient(135deg, %%A1%%, %%A2%%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.dev-badge span.role {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    color: #8ea3bf;
    letter-spacing: 0.05em;
}

@keyframes pulseDot {
    0%, 100% {
        opacity: 1;
        transform: scale(1);
    }

    50% {
        opacity: 0.4;
        transform: scale(0.8);
    }
}

@keyframes floatIn {
    from {
        opacity: 0;
        transform: translateY(-20px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Hero Section */
.hero {
    text-align: center;
    padding: 3rem 0;
    animation: fadeIn 1s ease-out;
    direction: %%DIR%%;
}

.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: %%A1%%;
    margin-bottom: 1rem;
}

.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(3rem, 5vw, 4.5rem);
    font-weight: 800;
    line-height: 1.1;
    color: #ffffff;
    margin-bottom: 1.5rem;
}

.hero h1 span {
    background: linear-gradient(135deg, %%A1%%, %%A2%%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-sub {
    font-size: 1.1rem;
    color: #a1b0c7;
    max-width: 600px;
    margin: 0 auto 2rem;
    line-height: 1.6;
}

/* Modern Glass Cards */
.glass-card {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 24px;
    padding: 2rem;
    backdrop-filter: blur(20px);
    box-shadow: 0 16px 40px rgba(0,0,0,0.2);
    direction: %%DIR%%;
}

/* FIXED: Single clean input box */
.stTextInput {
    background: transparent !important;
}

.stTextInput > div {
    background: transparent !important;
}

.stTextInput div[data-baseweb="input"] {
    background-color: rgba(0,0,0,0.3) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
    overflow: hidden !important;
    box-shadow: none !important;
}

.stTextInput div[data-baseweb="input"] input {
    background: transparent !important;
    background-color: transparent !important;
    color: white !important;
    font-size: 1.05rem !important;
    padding: 1rem !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}

.stTextInput div[data-baseweb="input"] input::placeholder {
    color: #a1a1aa !important;
    opacity: 1 !important;
}

.stTextInput div[data-baseweb="input"]:focus-within {
    border-color: %%A1%% !important;
    box-shadow: 0 0 15px %%A1_25%% !important;
}

/* Enhanced Button */
.stButton > button {
    background: linear-gradient(135deg, %%A1%%, %%A2%%) !important;
    color: white !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1.1rem !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.6rem 0 !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 10px 20px %%A1_20%% !important;
}

.stButton > button:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 15px 30px %%A1_40%% !important;
}

/* Step Cards Tracker */
.step-card {
    background: rgba(0,0,0,0.2);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 16px;
    padding: 1.2rem;
    margin-bottom: 1rem;
    position: relative;
    overflow: hidden;
    transition: all 0.3s ease;
    direction: %%DIR%%;
}

.step-card.active {
    border-color: %%A1_45%%;
    background: rgba(0,0,0,0.4);
    box-shadow: inset 4px 0 0 %%A1%%;
}

.step-card.done {
    border-color: %%A3_28%%;
    box-shadow: inset 4px 0 0 %%A3%%;
}

.step-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.4rem;
}

.step-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #fff;
}

.step-desc {
    font-size: 0.85rem;
    color: #8ea3bf;
}

.status-badge {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    padding: 0.2rem 0.6rem;
    border-radius: 8px;
    font-weight: 600;
    letter-spacing: 0.1em;
}

.status-badge.waiting {
    background: rgba(255,255,255,0.05);
    color: #8ea3bf;
}

.status-badge.running {
    background: %%A1_20%%;
    color: %%A1%%;
    border: 1px solid %%A1_45%%;
    animation: pulse 2s infinite;
}

.status-badge.done {
    background: %%A3_20%%;
    color: %%A3%%;
    border: 1px solid %%A3_45%%;
}

/* Typography */
h2, h3 {
    font-family: 'Syne', sans-serif !important;
    color: white;
}

/* Footer */
.footer {
    text-align: center;
    margin-top: 5rem;
    padding: 2rem 0;
    border-top: 1px solid rgba(255,255,255,0.1);
    color: #8ea3bf;
    font-family: 'DM Mono', monospace;
    font-size: 0.8rem;
}

.footer span {
    background: linear-gradient(135deg, %%A1%%, %%A2%%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: bold;
}

</style>
"""


def _hex_to_rgba(hex_color, alpha):
    hex_color = hex_color.lstrip("#")
    r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alpha})"


def build_css(theme, dir_attr, text_align):
    css = CSS

    repl = {
        "%%BG%%": theme["bg"],
        "%%BG2%%": theme["bg2"],
        "%%A1%%": theme["a1"],
        "%%A2%%": theme["a2"],
        "%%A3%%": theme["a3"],
        "%%GLOW1%%": theme["glow1"],
        "%%GLOW2%%": theme["glow2"],
        "%%GLOW3%%": theme["glow3"],
        "%%DIR%%": dir_attr,
        "%%TALIGN%%": text_align,
        "%%A1_20%%": _hex_to_rgba(theme["a1"], 0.20),
        "%%A1_25%%": _hex_to_rgba(theme["a1"], 0.25),
        "%%A1_35%%": _hex_to_rgba(theme["a1"], 0.35),
        "%%A1_40%%": _hex_to_rgba(theme["a1"], 0.40),
        "%%A1_45%%": _hex_to_rgba(theme["a1"], 0.45),
        "%%A3_20%%": _hex_to_rgba(theme["a3"], 0.20),
        "%%A3_28%%": _hex_to_rgba(theme["a3"], 0.28),
        "%%A3_45%%": _hex_to_rgba(theme["a3"], 0.45),
    }

    for token, val in repl.items():
        css = css.replace(token, val)

    return css


st.markdown(build_css(theme, dir_attr, text_align), unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════
# FLOATING BADGE
# ══════════════════════════════════════════════════════════════════════════
st.markdown(
    f"""
    <div class="dev-badge">
        <span class="dot"></span>
        <div>
            <span class="name">Syed Talha Ali Shah</span><br/>
            <span class="role">CS Engineer</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════
# HERO SECTION
# ══════════════════════════════════════════════════════════════════════════
st.markdown(
    f"""
    <div class="hero">
        <div class="hero-eyebrow">{T['eyebrow']}</div>
        <h1>{T['title_main']} <span>{T['title_accent']}</span></h1>
        <p class="hero-sub">{T['subtitle']}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ══════════════════════════════════════════════════════════════════════════
# MAIN LAYOUT
# ══════════════════════════════════════════════════════════════════════════
col_input, col_spacer, col_pipeline = st.columns([1.2, 0.1, 1])

with col_input:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    topic = st.text_input(
        T["input_label"],
        placeholder=T["input_placeholder"],
        key="topic_input",
        label_visibility="collapsed",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    run_btn = st.button(
        T["run_button"],
        use_container_width=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.caption(f"**{T['try_label']}** " + " | ".join(EXAMPLES))


def step_card(num, title, state, desc=""):
    badge_cls = state

    label = {
        "waiting": T["status_waiting"],
        "running": T["status_running"],
        "done": T["status_done"],
    }.get(state)

    st.markdown(
        f"""
        <div class="step-card {state}">
            <div class="step-header">
                <span class="step-title">{num}. {title}</span>
                <span class="status-badge {badge_cls}">{label}</span>
            </div>
            <div class="step-desc">{desc}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


with col_pipeline:
    st.subheader(T["pipeline_heading"])

    r = st.session_state.results

    def get_state(step):
        if not r and not st.session_state.running:
            return "waiting"

        steps = ["search", "reader", "writer", "critic"]

        if step in r:
            return "done"

        if st.session_state.running:
            for k in steps:
                if k not in r:
                    return "running" if k == step else "waiting"

        return "waiting"

    step_card(
        "01",
        T["step1_title"],
        get_state("search"),
        T["step1_desc"]
    )

    step_card(
        "02",
        T["step2_title"],
        get_state("reader"),
        T["step2_desc"]
    )

    step_card(
        "03",
        T["step3_title"],
        get_state("writer"),
        T["step3_desc"]
    )

    step_card(
        "04",
        T["step4_title"],
        get_state("critic"),
        T["step4_desc"]
    )

# ══════════════════════════════════════════════════════════════════════════
# RUN PIPELINE
# ══════════════════════════════════════════════════════════════════════════
if run_btn:
    if not topic.strip():
        st.warning(T["warning_empty"])
    else:
        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.done = False
        st.rerun()


if st.session_state.running and not st.session_state.done:
    results = {}
    topic_val = st.session_state.topic_input

    with st.spinner(T["spinner_search"]):
        search_agent = build_search_agent()

        sr = search_agent.invoke({
            "messages": [
                (
                    "user",
                    f"Find recent, reliable and detailed information about: {topic_val}"
                )
            ]
        })

        results["search"] = sr["messages"][-1].content
        st.session_state.results = dict(results)

    with st.spinner(T["spinner_reader"]):
        reader_agent = build_reader_agent()

        rr = reader_agent.invoke({
            "messages": [
                (
                    "user",
                    f"Based on the following search results about '{topic_val}', "
                    f"pick the most relevant URL and scrape it for deeper content.\n\n"
                    f"Search Results:\n{results['search'][:800]}"
                )
            ]
        })

        results["reader"] = rr["messages"][-1].content
        st.session_state.results = dict(results)

    with st.spinner(T["spinner_writer"]):
        research_combined = (
            f"SEARCH RESULTS:\n{results['search']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{results['reader']}"
        )

        results["writer"] = writer_chain.invoke({
            "topic": topic_val,
            "research": research_combined
        })

        st.session_state.results = dict(results)

    with st.spinner(T["spinner_critic"]):
        results["critic"] = critic_chain.invoke({
            "report": results["writer"]
        })

        st.session_state.results = dict(results)

    st.session_state.running = False
    st.session_state.done = True

    st.rerun()

# ══════════════════════════════════════════════════════════════════════════
# RESULTS SECTION
# ══════════════════════════════════════════════════════════════════════════
if r:
    st.divider()

    st.title(T["results_heading"])

    col_res1, col_res2 = st.columns(2)

    if "search" in r:
        with col_res1.expander(T["search_expander"]):
            st.write(r["search"])

    if "reader" in r:
        with col_res2.expander(T["reader_expander"]):
            st.write(r["reader"])

    if "writer" in r:
        st.markdown(f"### {T['report_label']}")

        st.markdown(
            '<div class="glass-card" style="margin-bottom: 2rem;">',
            unsafe_allow_html=True
        )

        st.markdown(r["writer"])

        st.markdown(
            '</div>',
            unsafe_allow_html=True
        )

        st.download_button(
            label=T["download_label"],
            data=r["writer"],
            file_name=f"research_report_{int(time.time())}.md",
            mime="text/markdown",
        )

    if "critic" in r:
        st.markdown(f"### {T['critic_label']}")
        st.info(r["critic"])

# ══════════════════════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════════════════════
st.markdown(
    f"""
    <div class="footer">
        {T['footer_notice']}
        <span>Syed Talha Ali Shah</span>
        — {T['footer_role']}
    </div>
    """,
    unsafe_allow_html=True,
)