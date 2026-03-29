"""
landing_page.py
Faithful Streamlit conversion of landing.html.
All sections: nav, hero (with terminal), features, how-it-works, CTA, footer.
Buttons are real st.button() calls — always work.
Dark theme is forced so it never flips white.
Mobile-first responsive design.
"""
import streamlit as st

LANDING_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&display=swap');

/* ── FORCE DARK ── */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"], .stApp, .main,
[data-testid="stMain"], [data-testid="stHeader"] {
    background-color: #0a0e1a !important;
    background: #0a0e1a !important;
    color: #e2e8f0 !important;
}
#MainMenu, header, footer,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] { display:none !important; }

.block-container {
    padding: 0 28px !important;
    max-width: 1620px !important;
    margin: auto !important;
}


/* ── SCROLLBAR ── */
::-webkit-scrollbar { width:5px; }
::-webkit-scrollbar-track { background:#0a0e1a; }
::-webkit-scrollbar-thumb { background:rgba(0,212,255,.3); border-radius:3px; }

/* ── CSS VARIABLES ── */
:root {
    --primary: #00d4ff;
    --primary-dark: #0099bb;
    --secondary: #7b61ff;
    --accent: #ff6b35;
    --danger: #ff4757;
    --warning: #ffa502;
    --success: #2ed573;
    --bg-dark: #0a0e1a;
    --bg-card: #111827;
    --bg-card-hover: #1a2235;
    --border: rgba(0,212,255,.15);
    --border-hover: rgba(0,212,255,.4);
    --text-primary: #e2e8f0;
    --text-secondary: #94a3b8;
    --text-muted: #475569;
    --font-mono: 'Share Tech Mono', monospace;
    --font-display: 'Orbitron', sans-serif;
    --glow: 0 0 20px rgba(0,212,255,.3);
    --glow-strong: 0 0 40px rgba(0,212,255,.5);
}

/* ── MATRIX BG ── */
.matrix-bg {
    position: fixed; inset: 0; z-index: 0; overflow: hidden; pointer-events: none;
}
.matrix-bg::before {
    content: '';
    position: absolute; inset: 0;
    background:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(0,212,255,.12), transparent),
        radial-gradient(ellipse 60% 60% at 80% 80%, rgba(123,97,255,.1), transparent),
        radial-gradient(ellipse 50% 40% at 20% 60%, rgba(0,212,255,.06), transparent);
    animation: bgPulse 8s ease-in-out infinite alternate;
}
@keyframes bgPulse {
    from { opacity:.6; }
    to   { opacity:1; }
}

/* ── GRID OVERLAY ── */
.grid-overlay {
    position: fixed; inset: 0; z-index: 0; pointer-events: none;
    background-image:
        linear-gradient(rgba(0,212,255,.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,212,255,.04) 1px, transparent 1px);
    background-size: 60px 60px;
    mask-image: radial-gradient(ellipse 80% 80% at 50% 50%, black 30%, transparent 100%);
}

/* ── OUTER WRAPPER ── */
.lp-outer { position: relative; z-index: 1; font-family: var(--font-mono); }

/* ═══════════════════════════════════════════
   NAVBAR
═══════════════════════════════════════════ */
.navbar {
    position: sticky; top: 0; z-index: 100;
    background: rgba(10,14,26,.9);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border);
    padding: 0 24px;
}
.nav-inner {
    max-width: 1200px; margin: 0 auto;
    display: flex; align-items: center; justify-content: space-between;
    height: 64px;
}
.nav-logo {
    display: flex; align-items: center; gap: 10px;
    font-family: var(--font-display); font-size: .9rem;
    font-weight: 700; color: var(--primary); letter-spacing: .1em;
    text-shadow: 0 0 20px rgba(0,212,255,.5);
}
.nav-logo-icon { font-size: 1.3rem; animation: iconSpin 10s linear infinite; }
@keyframes iconSpin { to { transform: rotate(360deg); } }

/* ═══════════════════════════════════════════
   HERO
═══════════════════════════════════════════ */
.hero-section {
    max-width: 1200px; margin: 0 auto;
    padding: 60px 24px 50px;
    display: grid; grid-template-columns: 1fr 1fr;
    gap: 48px; align-items: center;
}
.hero-badge {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(0,212,255,.08);
    border: 1px solid rgba(0,212,255,.25);
    border-radius: 50px; padding: 8px 18px;
    font-family: var(--font-mono); font-size: .7rem;
    letter-spacing: .1em; text-transform: uppercase; color: var(--primary);
    margin-bottom: 24px;
    opacity:0; animation: fadeUp .6s .1s ease forwards;
}
.pulse-dot {
    width: 8px; height: 8px; border-radius: 50%;
    background: var(--primary); box-shadow: 0 0 10px var(--primary);
    animation: pulseDot 1.5s ease infinite; flex-shrink: 0;
}
@keyframes pulseDot {
    0%,100% { transform: scale(1); opacity:1; }
    50% { transform: scale(1.4); opacity:.6; }
}
.hero-title {
    font-family: var(--font-display); font-weight: 900;
    font-size: clamp(1.8rem,3.5vw,3.2rem); line-height: 1.1;
    letter-spacing: .04em; margin-bottom: 20px;
    opacity:0; animation: fadeUp .6s .2s ease forwards;
}
.title-line-1 { display: block; color: var(--text-primary); }
.title-line-2 {
    display: block;
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
    filter: drop-shadow(0 0 20px rgba(0,212,255,.4));
}
.hero-desc {
    font-family: var(--font-mono); font-size: .86rem;
    color: var(--text-secondary); line-height: 1.8;
    margin-bottom: 32px;
    opacity:0; animation: fadeUp .6s .3s ease forwards;
}
.hero-stats {
    display: flex; gap: 28px; margin-top: 36px; flex-wrap: wrap;
    opacity:0; animation: fadeUp .6s .5s ease forwards;
}
.h-stat-num {
    display: block; font-family: var(--font-display);
    font-size: 1.5rem; font-weight: 700; color: var(--primary);
    text-shadow: 0 0 20px rgba(0,212,255,.4);
}
.h-stat-lbl {
    font-family: var(--font-mono); font-size: .65rem;
    letter-spacing: .08em; color: var(--text-muted); text-transform: uppercase;
}

/* ── TERMINAL ── */
.terminal-wrap { opacity:0; animation: fadeUp .6s .35s ease forwards; }
.terminal {
    background: #0d1117; border: 1px solid var(--border);
    border-radius: 12px; overflow: hidden;
    box-shadow: 0 25px 60px rgba(0,0,0,.5), var(--glow);
}
.terminal-hdr {
    background: #161b27; border-bottom: 1px solid var(--border);
    padding: 12px 18px;
    display: flex; align-items: center; gap: 12px;
}
.t-btns { display: flex; gap: 7px; }
.t-btn  { width: 12px; height: 12px; border-radius: 50%; }
.t-btn-r { background: #ff5f57; box-shadow: 0 0 6px #ff5f57; }
.t-btn-y { background: #ffbd2e; box-shadow: 0 0 6px #ffbd2e; }
.t-btn-g { background: #28ca41; box-shadow: 0 0 6px #28ca41; }
.terminal-title-bar {
    flex: 1; text-align: center;
    font-family: var(--font-mono); font-size: .72rem;
    color: var(--text-muted); letter-spacing: .06em;
}
.terminal-body { padding: 20px 18px; }
.t-line {
    display: flex; align-items: flex-start; gap: 10px;
    margin-bottom: 10px; font-family: var(--font-mono); font-size: .8rem;
    opacity: 0; animation: termReveal .3s ease forwards;
}
.t-line:nth-child(1) { animation-delay: .8s; }
.t-line:nth-child(2) { animation-delay: 1.4s; }
.t-line:nth-child(3) { animation-delay: 2.0s; }
.t-line:nth-child(4) { animation-delay: 2.6s; }
.t-line:nth-child(5) { animation-delay: 3.2s; }
.t-line:nth-child(6) { animation-delay: 3.8s; }
@keyframes termReveal { to { opacity:1; } }
.t-prompt  { color: var(--primary); font-weight: 700; flex-shrink:0; }
.t-default { color: var(--text-secondary); }
.t-success { color: var(--success); }
.t-warning { color: var(--warning); }
.t-error   { color: var(--danger); }
.t-info    { color: var(--primary); }
.t-cursor  {
    display: inline-block; width: 8px; height: 14px;
    background: var(--primary); margin-left: 2px;
    animation: blink .8s step-end infinite;
    vertical-align: text-bottom;
}
@keyframes blink { 50% { opacity:0; } }

/* ═══════════════════════════════════════════
   GLASS NEON BUTTON SYSTEM
═══════════════════════════════════════════ */
div[data-testid="stButton"] > button {
    height: 50px !important;
    border-radius: 12px !important;
    font-family: var(--font-display) !important;
    font-size: .82rem !important;
    letter-spacing: .07em !important;
    transition: all .35s ease !important;
    backdrop-filter: blur(10px);
}

/* PRIMARY CTA */
div[data-testid="stButton"].btn-hero > button {
    background: linear-gradient(135deg, #00d4ff, #7b61ff) !important;
    color: #05070f !important; border: none !important; font-weight: 700 !important;
    box-shadow: 0 0 0 1px rgba(255,255,255,.08) inset, 0 8px 25px rgba(0,212,255,.35), 0 0 25px rgba(0,212,255,.25);
}
div[data-testid="stButton"].btn-hero > button:hover {
    transform: translateY(-4px) scale(1.02) !important;
    box-shadow: 0 0 0 1px rgba(255,255,255,.15) inset, 0 18px 45px rgba(0,212,255,.55), 0 0 40px rgba(123,97,255,.35);
}
div[data-testid="stButton"].btn-hero > button:active {
    transform: translateY(1px) scale(.98) !important;
}

/* SECONDARY */
div[data-testid="stButton"].btn-secondary > button {
    background: rgba(255,255,255,.03) !important;
    color: var(--text-primary) !important;
    border: 1px solid rgba(0,212,255,.25) !important;
    box-shadow: 0 0 0 1px rgba(255,255,255,.05) inset, 0 5px 20px rgba(0,0,0,.35);
}
div[data-testid="stButton"].btn-secondary > button:hover {
    border-color: var(--primary) !important; color: var(--primary) !important;
    background: rgba(0,212,255,.08) !important;
    box-shadow: 0 10px 30px rgba(0,212,255,.25), 0 0 25px rgba(0,212,255,.2);
}

/* ── HIDE NAV LAUNCH BUTTON ON MOBILE ── */
@media (max-width: 768px) {
    .nav-launch-wrap { display: none !important; }
}

/* ═══════════════════════════════════════════
   SECTION SHARED
═══════════════════════════════════════════ */
.section-container { max-width: 1200px; margin: 0 auto; padding: 0 24px; }
.section-hdr { text-align: center; margin-bottom: 50px; }
.section-title {
    font-family: var(--font-display); font-weight: 700;
    font-size: clamp(1.4rem,3vw,2.2rem); color: var(--text-primary);
    letter-spacing: .06em; margin-bottom: 14px; text-transform: uppercase;
}
.section-desc { font-family: var(--font-mono); font-size: .85rem; color: var(--text-secondary); }

/* ═══════════════════════════════════════════
   FEATURES
═══════════════════════════════════════════ */
.features-section { padding: 80px 0; border-top: 1px solid var(--border); }
.features-grid {
    display: grid; grid-template-columns: repeat(3,1fr); gap: 18px;
}
.feature-card {
    background: var(--bg-card); border: 1px solid var(--border);
    border-radius: 14px; padding: 28px 22px;
    transition: all .3s ease; position: relative; overflow: hidden;
}
.feature-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, transparent, var(--primary), transparent);
    opacity: 0; transition: opacity .3s;
}
.feature-card:hover {
    border-color: var(--border-hover); background: var(--bg-card-hover);
    transform: translateY(-6px);
    box-shadow: 0 20px 40px rgba(0,0,0,.4), 0 0 30px rgba(0,212,255,.08);
}
.feature-card:hover::before { opacity: 1; }
.feature-icon-wrap {
    width: 48px; height: 48px; border-radius: 12px;
    background: rgba(0,212,255,.08); border: 1px solid rgba(0,212,255,.2);
    display: flex; align-items: center; justify-content: center;
    margin-bottom: 18px; transition: all .3s;
}
.feature-card:hover .feature-icon-wrap {
    background: rgba(0,212,255,.15); box-shadow: 0 0 20px rgba(0,212,255,.2);
}
.feature-icon-wrap svg { width: 22px; height: 22px; stroke: var(--primary); }
.feature-card-title {
    font-family: var(--font-display); font-weight: 700;
    font-size: .82rem; letter-spacing: .06em;
    text-transform: uppercase; color: var(--text-primary); margin-bottom: 10px;
}
.feature-card-desc { font-family: var(--font-mono); font-size: .79rem; color: var(--text-secondary); line-height: 1.7; }

/* ═══════════════════════════════════════════
   HOW IT WORKS
═══════════════════════════════════════════ */
.how-section { padding: 80px 0; border-top: 1px solid var(--border); }
.steps-row {
    display: grid; grid-template-columns: 1fr 60px 1fr 60px 1fr;
    align-items: center; gap: 0;
}
.step-box {
    background: var(--bg-card); border: 1px solid var(--border);
    border-radius: 14px; padding: 32px 24px; text-align: center;
    transition: all .3s;
}
.step-box:hover {
    border-color: var(--border-hover);
    box-shadow: 0 16px 40px rgba(0,0,0,.35), 0 0 20px rgba(0,212,255,.08);
    transform: translateY(-4px);
}
.step-number {
    font-family: var(--font-display); font-size: 2.2rem; font-weight: 900;
    color: var(--primary); opacity: .2; line-height: 1; margin-bottom: 14px;
    text-shadow: 0 0 20px rgba(0,212,255,.3);
}
.step-title {
    font-family: var(--font-display); font-size: .8rem; font-weight: 700;
    letter-spacing: .08em; text-transform: uppercase;
    color: var(--text-primary); margin-bottom: 10px;
}
.step-desc { font-family: var(--font-mono); font-size: .77rem; color: var(--text-secondary); line-height: 1.65; }
.step-connector { display: flex; align-items: center; justify-content: center; }
.connector-line {
    width: 40px; height: 1px;
    background: linear-gradient(90deg, var(--primary), var(--secondary));
    box-shadow: 0 0 8px rgba(0,212,255,.4); position: relative;
}
.connector-line::after {
    content: '▶'; position: absolute; right: -8px; top: 50%;
    transform: translateY(-50%); color: var(--secondary); font-size: .6rem;
}

/* ═══════════════════════════════════════════
   CTA SECTION
═══════════════════════════════════════════ */
.cta-section { padding: 80px 0; border-top: 1px solid var(--border); }
.cta-box {
    background: linear-gradient(135deg, rgba(0,212,255,.06), rgba(123,97,255,.08));
    border: 1px solid rgba(0,212,255,.2); border-radius: 20px;
    padding: 70px 40px; text-align: center; position: relative; overflow: hidden;
}
.cta-box::before {
    content: ''; position: absolute; top: 0; left: 50%; transform: translateX(-50%);
    width: 300px; height: 1px;
    background: linear-gradient(90deg, transparent, var(--primary), transparent);
}
.cta-box::after {
    content: ''; position: absolute; bottom: 0; left: 50%; transform: translateX(-50%);
    width: 200px; height: 1px;
    background: linear-gradient(90deg, transparent, var(--secondary), transparent);
}
.cta-title {
    font-family: var(--font-display); font-weight: 700;
    font-size: clamp(1.4rem,3vw,2.2rem); letter-spacing: .04em;
    color: var(--text-primary); margin-bottom: 14px; text-transform: uppercase;
}
.cta-desc { font-family: var(--font-mono); font-size: .87rem; color: var(--text-secondary); margin-bottom: 36px; line-height: 1.7; }

/* ═══════════════════════════════════════════
   FOOTER
═══════════════════════════════════════════ */
.footer-section {
    border-top: 1px solid var(--border);
    padding: 50px 0 28px;
    background: rgba(0,0,0,.3);
}
.footer-inner { max-width: 1200px; margin: 0 auto; padding: 0 24px; }
.footer-top {
    display: grid; grid-template-columns: 1.5fr 1fr 1fr 1fr;
    gap: 36px; margin-bottom: 40px;
}
.footer-brand-logo {
    display: flex; align-items: center; gap: 10px;
    font-family: var(--font-display); font-size: .85rem; font-weight: 700;
    color: var(--primary); letter-spacing: .1em; margin-bottom: 12px;
}
.footer-tagline { font-family: var(--font-mono); font-size: .76rem; color: var(--text-muted); line-height: 1.6; }
.footer-col-title {
    font-family: var(--font-display); font-size: .7rem; font-weight: 700;
    letter-spacing: .12em; text-transform: uppercase;
    color: var(--primary); margin-bottom: 16px;
}
.footer-link {
    display: block; font-family: var(--font-mono); font-size: .76rem;
    color: var(--text-muted); text-decoration: none;
    margin-bottom: 10px; letter-spacing: .04em; transition: color .2s;
}
.footer-link:hover { color: var(--primary); }
.footer-bottom {
    border-top: 1px solid var(--border); padding-top: 22px;
    font-family: var(--font-mono); font-size: .72rem;
    color: var(--text-muted); letter-spacing: .05em; text-align: center;
}

/* ─── Animations ─── */
@keyframes fadeUp { from{opacity:0;transform:translateY(20px)} to{opacity:1;transform:translateY(0)} }

/* ══════════════════════════════════════════
   MOBILE RESPONSIVE OVERRIDES
══════════════════════════════════════════ */

/* Tablet: 768px - 960px */
@media (max-width: 960px) {
    .hero-section {
        grid-template-columns: 1fr;
        padding: 48px 20px 40px;
        gap: 36px;
    }
    .features-grid { grid-template-columns: repeat(2,1fr); gap: 14px; }
    .steps-row     { grid-template-columns: 1fr; gap: 16px; }
    .step-connector { display: none; }
    .footer-top    { grid-template-columns: 1fr 1fr; gap: 28px; }

    .terminal-wrap { padding: 0 0 20px !important; }
    .hero-stats    { gap: 20px; }
    div[data-testid="stButton"] > button { height: 46px !important; }
}

/* Mobile: max 768px */
@media (max-width: 768px) {
    .block-container { padding: 0 !important; }

    /* ── Hide the floating nav launch button on mobile ── */
    .nav-launch-wrap { display: none !important; }

    .navbar { padding: 0 16px; }
    .nav-inner { height: 56px; }
    .nav-logo  { font-size: .78rem; }
    .nav-logo-icon { font-size: 1.1rem; }

    .hero-section { padding: 36px 16px 32px; gap: 28px; }
    .hero-title   { font-size: clamp(1.5rem, 6vw, 2rem) !important; margin-bottom: 14px; }
    .hero-desc    { font-size: .78rem; margin-bottom: 20px; }
    .hero-badge   { font-size: .62rem; padding: 6px 14px; margin-bottom: 18px; }
    .hero-stats   { gap: 18px; flex-wrap: wrap; margin-top: 24px; }
    .h-stat-num   { font-size: 1.25rem; }
    .h-stat-lbl   { font-size: .58rem; }

    .terminal-body { padding: 16px 14px; }
    .t-line        { font-size: .72rem; gap: 8px; margin-bottom: 8px; }
    .terminal-title-bar { font-size: .65rem; }

    .features-section { padding: 56px 0; }
    .features-grid    { grid-template-columns: 1fr; padding: 0 16px; gap: 12px; }
    .feature-card     { padding: 22px 18px; }
    .feature-card-title { font-size: .76rem; }
    .feature-card-desc  { font-size: .74rem; }
    .feature-icon-wrap  { width: 42px; height: 42px; border-radius: 10px; }

    .how-section   { padding: 56px 0; }
    .step-box      { padding: 24px 18px; }
    .step-number   { font-size: 1.8rem; }
    .step-title    { font-size: .75rem; }
    .step-desc     { font-size: .72rem; }

    .cta-section { padding: 56px 0; }
    .cta-box     { padding: 44px 20px; border-radius: 16px; }
    .cta-title   { font-size: clamp(1.2rem, 5vw, 1.8rem); }
    .cta-desc    { font-size: .78rem; }

    .footer-section { padding: 40px 0 24px; }
    .footer-top     { grid-template-columns: 1fr; gap: 22px; }
    .footer-inner   { padding: 0 16px; }
    .footer-bottom  { font-size: .66rem; }

    .section-container { padding: 0 16px; }
    .section-hdr       { margin-bottom: 36px; }
    .section-title     { font-size: clamp(1.2rem, 5vw, 1.8rem); }
    .section-desc      { font-size: .78rem; }

    /* ── Compact wide buttons on mobile ── */
    div[data-testid="stButton"] > button {
        height: 42px !important;
        font-size: .76rem !important;
        letter-spacing: .04em !important;
        border-radius: 10px !important;
        padding: 0 16px !important;
    }

    /* Hero CTA buttons — stack full width and tighter */
    div[data-testid="stButton"].btn-hero > button,
    div[data-testid="stButton"].btn-secondary > button {
        height: 42px !important;
        width: 100% !important;
    }

    /* CTA section button full width override */
    .cta-launch-wrap div[data-testid="stButton"] > button {
        height: 42px !important;
        width: 100% !important;
    }

    /* Nav launch column completely invisible (pointer-events off too) */
    .nav-launch-wrap,
    .nav-launch-wrap * {
        display: none !important;
        pointer-events: none !important;
        height: 0 !important;
        overflow: hidden !important;
    }
}

/* Small mobile: max 480px */
@media (max-width: 480px) {
    .hero-section  { padding: 28px 12px 24px; }
    .hero-badge    { font-size: .58rem; }
    .hero-stats    { gap: 14px; }
    .section-container { padding: 0 12px; }
    .cta-box       { padding: 36px 14px; }
    .terminal-body { padding: 12px 10px; }
    .t-line        { font-size: .68rem; }
    .feature-card  { padding: 18px 14px; }
    .step-box      { padding: 20px 14px; }

    div[data-testid="stButton"] > button {
        height: 40px !important;
        font-size: .72rem !important;
        border-radius: 8px !important;
    }
}
</style>
"""


def show_landing_page():
    """
    Renders landing.html faithfully as a Streamlit page.
    Returns True when any primary CTA button is clicked.
    """
    st.markdown(LANDING_CSS, unsafe_allow_html=True)

    # Animated BG layers
    st.markdown("""
    <div class="matrix-bg"></div>
    <div class="grid-overlay"></div>
    <div class="lp-outer">
    """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════════════════════
    # NAVBAR — logo on left, Launch Scanner on right
    # ═══════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div class="navbar">
        <div class="nav-inner">
            <div class="nav-logo">
                <span class="nav-logo-icon">◈</span>
                AI POWERED
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Nav launch button aligned right — hidden on mobile via CSS
    _, nav_btn_col = st.columns([5, 1])
    with nav_btn_col:
        st.markdown('<div class="nav-launch-wrap" style="margin-top:-50px; margin-right:8px"><div class="btn-hero">',
                    unsafe_allow_html=True)
        nav_launch = st.button("Launch →", key="nav_launch", use_container_width=True)
        st.markdown('</div></div>', unsafe_allow_html=True)
    # ═══════════════════════════════════════════════════════════════════════════
    # HERO
    # ═══════════════════════════════════════════════════════════════════════════
    h_left, h_right = st.columns([1, 1], gap="large")

    with h_left:
        st.markdown("""
        <div class="hero-section" style="display:block;padding-right:0;padding-left:40px;padding-bottom:0;">
            <div class="hero-badge">
                <span class="pulse-dot"></span>
                AI-Powered Security Analysis
            </div>
            <h1 class="hero-title">
                <span class="title-line-1">DETECT THREATS</span>
                <span class="title-line-2">BEFORE THEY STRIKE</span>
            </h1>
            <p class="hero-desc">
                Advanced vulnerability scanning powered by artificial intelligence.
                Identify XSS, SQL injection, missing headers, and security risks in real-time.
            </p>
        </div>
        """, unsafe_allow_html=True)

        bc1, bc2 = st.columns([1, 1])
        with bc1:
            st.markdown('<div class="btn-hero" style="margin-top:0;padding-left:40px">', unsafe_allow_html=True)
            hero_launch = st.button("⚡  Start Scanning", key="hero_launch", use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        with bc2:
            st.markdown('<div class="btn-secondary" style="margin-top:0">', unsafe_allow_html=True)
            st.button("Learn More", key="hero_learn", use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class="hero-stats" style="padding-left:40px;padding-bottom:60px;">
            <div>
                <span class="h-stat-num">10K+</span>
                <span class="h-stat-lbl">Sites Scanned</span>
            </div>
            <div>
                <span class="h-stat-num">99.8%</span>
                <span class="h-stat-lbl">Accuracy Rate</span>
            </div>
            <div>
                <span class="h-stat-num">50ms</span>
                <span class="h-stat-lbl">Avg Response</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with h_right:
        st.markdown("""
        <div class="terminal-wrap" style="padding:60px 32px 50px 0;">
            <div class="terminal">
                <div class="terminal-hdr">
                    <div class="t-btns">
                        <span class="t-btn t-btn-r"></span>
                        <span class="t-btn t-btn-y"></span>
                        <span class="t-btn t-btn-g"></span>
                    </div>
                    <span class="terminal-title-bar">vulnerability-scan.log</span>
                </div>
                <div class="terminal-body">
                    <div class="t-line"><span class="t-prompt">$</span><span class="t-default">Initializing AI Sentinel...</span></div>
                    <div class="t-line"><span class="t-prompt">$</span><span class="t-success">✓ Neural network loaded</span></div>
                    <div class="t-line"><span class="t-prompt">$</span><span class="t-success">✓ Threat database updated</span></div>
                    <div class="t-line"><span class="t-prompt">$</span><span class="t-warning">⚠ XSS vulnerability detected</span></div>
                    <div class="t-line"><span class="t-prompt">$</span><span class="t-error">✗ SQL injection risk: HIGH</span></div>
                    <div class="t-line"><span class="t-prompt">$</span><span class="t-info">ℹ Generating report...<span class="t-cursor"></span></span></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════════════════════
    # FEATURES
    # ═══════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div id="features" class="features-section">
        <div class="section-container">
            <div class="section-hdr">
                <h2 class="section-title">Arsenal of Detection Tools</h2>
                <p class="section-desc">Military-grade security analysis powered by machine learning</p>
            </div>
            <div class="features-grid">
                <div class="feature-card">
                    <div class="feature-icon-wrap">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M12 2L2 7l10 5 10-5-10-5z"/>
                            <path d="M2 17l10 5 10-5M2 12l10 5 10-5"/>
                        </svg>
                    </div>
                    <div class="feature-card-title">XSS Detection</div>
                    <p class="feature-card-desc">Identify cross-site scripting vulnerabilities with pattern recognition and AI analysis.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon-wrap">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <rect x="3" y="3" width="18" height="18" rx="2"/>
                            <path d="M3 9h18M9 21V9"/>
                        </svg>
                    </div>
                    <div class="feature-card-title">SQL Injection</div>
                    <p class="feature-card-desc">Advanced detection of SQL injection attacks before they compromise your database.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon-wrap">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                        </svg>
                    </div>
                    <div class="feature-card-title">Header Analysis</div>
                    <p class="feature-card-desc">Scan security headers including CSP, X-Frame-Options, and content type policies.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon-wrap">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <circle cx="12" cy="12" r="10"/>
                            <path d="M12 6v6l4 2"/>
                        </svg>
                    </div>
                    <div class="feature-card-title">Real-time Scanning</div>
                    <p class="feature-card-desc">Instant vulnerability assessment with live status updates and progress tracking.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon-wrap">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>
                            <polyline points="3.27 6.96 12 12.01 20.73 6.96"/>
                            <line x1="12" y1="22.08" x2="12" y2="12"/>
                        </svg>
                    </div>
                    <div class="feature-card-title">AI-Powered Analysis</div>
                    <p class="feature-card-desc">Groq LLM integration provides intelligent threat assessment and recommendations.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon-wrap">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                            <polyline points="14 2 14 8 20 8"/>
                            <line x1="16" y1="13" x2="8" y2="13"/>
                            <line x1="16" y1="17" x2="8" y2="17"/>
                            <polyline points="10 9 9 9 8 9"/>
                        </svg>
                    </div>
                    <div class="feature-card-title">Detailed Reports</div>
                    <p class="feature-card-desc">Comprehensive security reports with risk levels, deductions, and remediation steps.</p>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════════════════════
    # HOW IT WORKS
    # ═══════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div id="how" class="how-section">
        <div class="section-container">
            <div class="section-hdr">
                <h2 class="section-title">How It Works</h2>
                <p class="section-desc">Three simple steps to comprehensive security analysis</p>
            </div>
            <div class="steps-row">
                <div class="step-box">
                    <div class="step-number">01</div>
                    <div class="step-title">Submit URL</div>
                    <p class="step-desc">Enter the target website URL you want to scan for vulnerabilities</p>
                </div>
                <div class="step-connector"><div class="connector-line"></div></div>
                <div class="step-box">
                    <div class="step-number">02</div>
                    <div class="step-title">AI Analysis</div>
                    <p class="step-desc">Our AI engine performs multi-layer security checks and threat detection</p>
                </div>
                <div class="step-connector"><div class="connector-line"></div></div>
                <div class="step-box">
                    <div class="step-number">03</div>
                    <div class="step-title">Get Report</div>
                    <p class="step-desc">Receive detailed vulnerability report with risk assessment and fixes</p>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════════════════════
    # CTA SECTION
    # ═══════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div class="cta-section">
        <div class="section-container">
            <div class="cta-box">
                <h2 class="cta-title">Ready to Secure Your Web Assets?</h2>
                <p class="cta-desc">
                    Start scanning now and protect your applications<br>
                    from critical vulnerabilities
                </p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    _, cta_col, _ = st.columns([1, 2, 1])
    with cta_col:
        st.markdown('<div class="btn-hero" style="margin-top:-52px">', unsafe_allow_html=True)
        cta_launch = st.button("🚀  Launch Scanner Now", key="cta_launch", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ═══════════════════════════════════════════════════════════════════════════
    # FOOTER
    # ═══════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div class="footer-section">
        <div class="footer-inner">
            <div class="footer-top">
                <div>
                    <div class="footer-brand-logo"><span>◈</span> AI POWERED</div>
                    <p class="footer-tagline">Advanced threat detection powered by AI</p>
                </div>
                <div>
                    <div class="footer-col-title">Product</div>
                    <a href="#features" class="footer-link">Features</a>
                    <a href="#how"      class="footer-link">How It Works</a>
                    <a href="#"         class="footer-link">Dashboard</a>
                </div>
                <div>
                    <div class="footer-col-title">Resources</div>
                    <a href="#" class="footer-link">Documentation</a>
                    <a href="#" class="footer-link">API Reference</a>
                    <a href="#" class="footer-link">Security Guide</a>
                </div>
                <div>
                    <div class="footer-col-title">Company</div>
                    <a href="#" class="footer-link">About</a>
                    <a href="#" class="footer-link">Privacy</a>
                    <a href="#" class="footer-link">Terms</a>
                </div>
            </div>
            <div class="footer-bottom">
                &copy; 2026 AI POWERED. All rights reserved.
            </div>
        </div>
    </div>
    </div><!-- close lp-outer -->
    """, unsafe_allow_html=True)

    return nav_launch or hero_launch or cta_launch