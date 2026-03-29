import streamlit as st
import json
from datetime import datetime
from groq_orchestrator import GroqOrchestrator
# from subdomain_scanner import SubdomainScanner
from vulnerability_detector import VulnerabilityDetector
# from report_generator import ReportGenerator
from landing_page import show_landing_page
from login_page import show_login_page, show_register_page, show_logout_button






# ── Page config ───────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="AI Vulnerability Scanner",
    layout="wide",
    page_icon="🛡️",
    initial_sidebar_state="auto"
)

# ── FORCE DARK BASE ───────────────────────────────────────────────────────────



st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap');

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"], .stApp, .main,
[data-testid="stMain"],
[data-testid="stHeader"],
[data-testid="stSidebarContent"],
section[data-testid="stSidebar"] > div:first-child {
    background-color: #04080f !important;
    background: #04080f !important;
    color: #dde6f0 !important;
}

#MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] { display: none !important; visibility: hidden !important; }

::-webkit-scrollbar { width:6px; height:6px; }
::-webkit-scrollbar-track { background: #04080f; }
::-webkit-scrollbar-thumb { background: rgba(0,255,224,.2); border-radius:3px; }
::-webkit-scrollbar-thumb:hover { background: rgba(0,255,224,.4); }

.stApp::after {
    content:''; position:fixed; inset:0; z-index:0; pointer-events:none;
    background-image:
        linear-gradient(rgba(0,255,224,.022) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,255,224,.022) 1px, transparent 1px);
    background-size: 56px 56px;
}
</style>
""", unsafe_allow_html=True)

# ── Scanner page CSS ──────────────────────────────────────────────────────────
SCANNER_CSS = """
<style>
:root {
    --neon: #00ffe0; --neon2: #7b2fff; --neon3: #ff2f6e;
    --bg: #04080f; --card: rgba(255,255,255,.032);
    --border: rgba(255,255,255,.08); --text: #dde6f0; --muted: #4e5f74;
}

.block-container { padding: 1.4rem 2rem !important; max-width: 100% !important; }

h1,h2,h3,h4 { font-family:'Syne',sans-serif !important; color:var(--text) !important; }
p,li { color:#8898aa !important; font-family:'Syne',sans-serif !important; }

/* ── HEADER BAR ── */
.scanner-header {
    display:flex; align-items:center; justify-content:space-between;
    padding:16px 24px; flex-wrap: wrap; gap: 12px;
    background:rgba(255,255,255,.025); border:1px solid rgba(255,255,255,.07);
    border-radius:16px; margin-bottom:24px; position:relative; overflow:hidden;
}
.scanner-header::before {
    content:''; position:absolute; top:0; left:0; right:0; height:1px;
    background:linear-gradient(90deg,transparent,#00ffe0,transparent);
}
.hdr-logo { display:flex; align-items:center; gap:14px; }
.hdr-icon {
    width:40px; height:40px; background:rgba(0,255,224,.1);
    border:1px solid rgba(0,255,224,.25); border-radius:12px;
    display:flex; align-items:center; justify-content:center; font-size:1.2rem;
    flex-shrink: 0;
}
.hdr-title { font-size:1.05rem; font-weight:800; color:#dde6f0 !important; letter-spacing:-.01em; margin:0; font-family:'Syne',sans-serif; }
.hdr-sub   { font-family:'Space Mono',monospace; font-size:.6rem; color:#4e5f74; letter-spacing:.08em; margin-top:2px; }
.hdr-badge {
    display:flex; align-items:center; gap:7px;
    background:rgba(0,255,224,.07); border:1px solid rgba(0,255,224,.2);
    border-radius:50px; padding:6px 14px;
    font-family:'Space Mono',monospace; font-size:.63rem; color:#00ffe0; letter-spacing:.08em;
}
.pulse-dot {
    width:7px; height:7px; border-radius:50%;
    background:#00ffe0; box-shadow:0 0 8px #00ffe0;
    animation:hdpulse 2s ease infinite; flex-shrink: 0;
}
@keyframes hdpulse { 50%{opacity:.2;} }

/* ── METRICS ── */
[data-testid="stMetric"] {
    background:rgba(255,255,255,.03) !important;
    border:1px solid rgba(255,255,255,.07) !important;
    border-radius:14px !important; padding:16px 18px !important;
    transition:border-color .25s;
}
[data-testid="stMetric"]:hover { border-color:rgba(0,255,224,.22) !important; }
[data-testid="stMetricLabel"] {
    font-family:'Space Mono',monospace !important; font-size:.62rem !important;
    letter-spacing:.12em !important; text-transform:uppercase !important; color:#4e5f74 !important;
}
[data-testid="stMetricValue"] {
    font-family:'Syne',sans-serif !important; font-size:1.7rem !important;
    font-weight:800 !important; color:#dde6f0 !important;
}

/* ── TEXT INPUT ── */
.stTextInput label {
    font-family:'Space Mono',monospace !important; font-size:.65rem !important;
    letter-spacing:.15em !important; text-transform:uppercase !important; color:#4e5f74 !important;
}
.stTextInput > div > div > input {
    background:rgba(255,255,255,.04) !important; border:1px solid rgba(255,255,255,.09) !important;
    border-radius:11px !important; color:#dde6f0 !important;
    font-family:'Space Mono',monospace !important; font-size:.85rem !important;
    padding:12px 15px !important; transition:border-color .25s,box-shadow .25s !important;
    caret-color:#00ffe0 !important;
}
.stTextInput > div > div > input::placeholder { color:#2a3a4a !important; }
.stTextInput > div > div > input:focus {
    border-color:#00ffe0 !important; box-shadow:0 0 0 3px rgba(0,255,224,.1) !important;
}

/* ── BUTTONS ── */
.stButton > button[kind="primary"] {
    background:#00ffe0 !important; color:#04080f !important;
    font-family:'Syne',sans-serif !important; font-weight:700 !important;
    font-size:.88rem !important; border:none !important; border-radius:10px !important;
    padding:12px 22px !important; letter-spacing:.02em !important;
    box-shadow:0 0 24px rgba(0,255,224,.25) !important; transition:all .25s ease !important;
}
.stButton > button[kind="primary"]:hover {
    transform:translateY(-2px) !important; box-shadow:0 0 42px rgba(0,255,224,.45) !important;
}
.stButton > button[kind="secondary"] {
    background:rgba(255,255,255,.04) !important; color:#dde6f0 !important;
    border:1px solid rgba(255,255,255,.1) !important; border-radius:10px !important;
    font-family:'Syne',sans-serif !important; font-weight:600 !important; transition:all .25s !important;
}
.stButton > button[kind="secondary"]:hover {
    border-color:rgba(0,255,224,.35) !important; color:#00ffe0 !important;
}
div.sign-out-btn button {
    background:rgba(255,47,110,.08) !important; color:#ff8fab !important;
    border:1px solid rgba(255,47,110,.2) !important; border-radius:10px !important;
    font-family:'Syne',sans-serif !important; font-weight:600 !important;
    width:100% !important; transition:all .2s !important;
}
div.sign-out-btn button:hover { background:rgba(255,47,110,.15) !important; border-color:rgba(255,47,110,.4) !important; }

/* ── BACK TO HOME (scanner) ── */
div.back-home-scanner button {
    background: rgba(0,255,224,.05) !important;
    color: #00ffe0 !important;
    border: 1px solid rgba(0,255,224,.2) !important;
    border-radius: 50px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: .62rem !important; letter-spacing: .14em !important;
    text-transform: uppercase !important;
    height: 36px !important; padding: 0 16px !important;
    transition: all .25s ease !important;
}
div.back-home-scanner button:hover {
    background: rgba(0,255,224,.12) !important;
    border-color: #00ffe0 !important;
    box-shadow: 0 0 14px rgba(0,255,224,.2) !important;
}

/* ── SLIDERS ── */
[data-baseweb="slider"] [data-testid="stThumb"],
[role="slider"] { background:#00ffe0 !important; border-color:#00ffe0 !important; }

/* ── CHECKBOXES ── */
.stCheckbox label { color:#8898aa !important; font-size:.86rem !important; }

/* ── PROGRESS ── */
.stProgress > div { background:rgba(255,255,255,.05) !important; border-radius:10px !important; }
.stProgress > div > div {
    background:linear-gradient(90deg,#7b2fff,#00ffe0) !important;
    border-radius:10px !important; box-shadow:0 0 12px rgba(0,255,224,.28) !important;
}

/* ── EXPANDERS ── */
[data-testid="stExpander"] summary {
    background:rgba(255,255,255,.03) !important; border:1px solid rgba(255,255,255,.07) !important;
    border-radius:10px !important; color:#dde6f0 !important;
    font-family:'Syne',sans-serif !important; font-weight:600 !important;
    transition:border-color .2s !important;
}
[data-testid="stExpander"] summary:hover { border-color:rgba(0,255,224,.2) !important; }
[data-testid="stExpander"] details[open] summary { border-radius:10px 10px 0 0 !important; }
[data-testid="stExpander"] > div > div {
    background:rgba(255,255,255,.015) !important; border:1px solid rgba(255,255,255,.06) !important;
    border-top:none !important; border-radius:0 0 10px 10px !important;
}

/* ── ALERTS ── */
.stAlert { border-radius:10px !important; font-family:'Space Mono',monospace !important; font-size:.75rem !important; border:none !important; }

/* ── DOWNLOAD BUTTONS ── */
.stDownloadButton > button {
    background:rgba(255,255,255,.04) !important; border:1px solid rgba(255,255,255,.1) !important;
    border-radius:10px !important; color:#dde6f0 !important;
    font-family:'Syne',sans-serif !important; font-weight:600 !important; transition:all .2s !important;
}
.stDownloadButton > button:hover { border-color:#00ffe0 !important; color:#00ffe0 !important; }

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background:rgba(4,8,15,.97) !important;
    border-right:1px solid rgba(255,255,255,.06) !important;
}
[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3 {
    color:#dde6f0 !important; font-size:.75rem !important;
    font-weight:700 !important; letter-spacing:.12em !important; text-transform:uppercase !important;
    font-family:'Space Mono',monospace !important;
}
[data-testid="stSidebar"] label { color:#8898aa !important; font-size:.84rem !important; }
[data-testid="stSidebar"] hr { border-color:rgba(255,255,255,.06) !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color:#8898aa !important; }

/* ── SCAN ROW ── */
.scan-row {
    background:rgba(255,255,255,.025); border:1px solid rgba(255,255,255,.07);
    border-radius:14px; padding:18px 22px; margin-bottom:16px;
}

/* ── STEP CARDS ── */
.step-card {
    background:rgba(255,255,255,.025); border:1px solid rgba(255,255,255,.07);
    border-radius:12px; padding:14px 16px; text-align:center; transition:border-color .2s;
}
.step-card:hover { border-color:rgba(0,255,224,.2); }
.step-card-num  { font-family:'Space Mono',monospace; font-size:.58rem; letter-spacing:.15em; color:#00ffe0; display:block; margin-bottom:4px; text-transform:uppercase; }
.step-card-text { font-size:.8rem; color:#8898aa; font-family:'Syne',sans-serif; }

/* ── DIVIDER LABEL ── */
.div-label { display:flex; align-items:center; gap:14px; margin:28px 0 20px; }
.div-label span {
    font-family:'Space Mono',monospace; font-size:.58rem; letter-spacing:.2em;
    color:#00ffe0; text-transform:uppercase; white-space:nowrap;
}
.div-label::before,.div-label::after { content:''; flex:1; height:1px; background:rgba(0,255,224,.12); }

/* ── FOOTER ── */
.site-footer {
    text-align:center; padding:24px;
    font-family:'Space Mono',monospace; font-size:.65rem;
    letter-spacing:.08em; color:#4e5f74; margin-top:32px;
    border-top:1px solid rgba(255,255,255,.05);
}
.site-footer em { color:#00ffe0; font-style:normal; }

/* ── CODE BLOCKS ── */
[data-testid="stCode"] {
    background:rgba(255,255,255,.03) !important; border:1px solid rgba(255,255,255,.07) !important;
    border-radius:10px !important;
}

button[kind="header"] { color: #00ffe0 !important; }
section[data-testid="stSidebar"] { transition: transform 0.3s ease !important; }

/* ══════════════════════════════════════════
   MOBILE RESPONSIVE — SCANNER
══════════════════════════════════════════ */
@media (max-width: 768px) {
    .block-container { padding: 0.8rem 0.9rem !important; }

    .scanner-header { padding: 14px 16px; border-radius: 12px; margin-bottom: 16px; }
    .hdr-title { font-size: .9rem !important; }
    .hdr-sub   { font-size: .54rem !important; }
    .hdr-badge { font-size: .58rem !important; padding: 5px 10px !important; }

    /* Stack metrics 2x2 on mobile */
    [data-testid="stMetric"] { padding: 12px 14px !important; }
    [data-testid="stMetricValue"] { font-size: 1.4rem !important; }
    [data-testid="stMetricLabel"] { font-size: .56rem !important; }

    .scan-row { padding: 14px 14px; border-radius: 12px; }
    .step-card { padding: 11px 12px; border-radius: 10px; }
    .step-card-num  { font-size: .54rem; }
    .step-card-text { font-size: .72rem; }

    .div-label { margin: 20px 0 16px; }
    .div-label span { font-size: .54rem; }

    .site-footer { padding: 18px; font-size: .6rem; }

    /* Download buttons full width on mobile */
    .stDownloadButton > button { font-size: .78rem !important; }

    /* Vulnerability cards */
    .stAlert { font-size: .7rem !important; }
}

@media (max-width: 480px) {
    .block-container { padding: 0.6rem 0.7rem !important; }
    .scanner-header  { padding: 12px 12px; }
    .hdr-title       { font-size: .82rem !important; }
    .hdr-icon        { width: 34px; height: 34px; font-size: 1rem; }
    [data-testid="stMetricValue"] { font-size: 1.25rem !important; }

    .stButton > button[kind="primary"] {
        font-size: .78rem !important; padding: 10px 14px !important;
    }
}
</style>
"""

# ── Session defaults ───────────────────────────────────────────────────────────
for k, v in {
    'page': 'landing',
    'authenticated': False,
    'show_register': False,
    'scan_completed': False,
    'domain_info': None,
    'subdomains': [],
    'vulnerabilities': [],
    'final_report': None,
    'scan_history': [],
    'direct_login_attempt': False,
}.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ══════════════════════════════════════════════════════════════════════════════
# ROUTING
# ══════════════════════════════════════════════════════════════════════════════
    
# ── LANDING PAGE ──────────────────────────────────────────────────────────────
if st.session_state.page == 'landing' and not st.session_state.authenticated:
    navigated = show_landing_page()
    if navigated:
        st.session_state.page = 'login'
        st.session_state.direct_login_attempt = False   # came from landing CTA
        st.rerun()

# ── LOGIN / REGISTER ──────────────────────────────────────────────────────────
elif not st.session_state.authenticated:
    # Detect direct login (URL typed, not from landing CTA button)
    if st.session_state.page != 'login' or st.session_state.get('direct_login_attempt') is None:
        st.session_state.direct_login_attempt = True

    if st.session_state.show_register:
        show_register_page()
    else:
        show_login_page()

# ── MAIN SCANNER ──────────────────────────────────────────────────────────────
else:
    st.markdown(SCANNER_CSS, unsafe_allow_html=True)

    # Header row — includes Back to Home
    hdr_col, badge_col = st.columns([1, 1])
    with hdr_col:
        st.markdown("""
        <div class="scanner-header">
            <div class="hdr-logo">
                <div class="hdr-icon">🛡️</div>
                <div>
                    <div class="hdr-title">AI Vulnerability Scanner</div>
                    <div class="hdr-sub">// Groq Cloud AI + Machine Learning</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Back to Home button — top left below header
    home_col, _ = st.columns([1, 5])
    with home_col:
        st.markdown('<div class="back-home-scanner">', unsafe_allow_html=True)
        if st.button("← Back to Home", key="scanner_home", use_container_width=True):
            # Sign out and go to landing
            for k in ["authenticated", "username", "user_info", "login_time", "remember_me"]:
                st.session_state.pop(k, None)
            st.session_state.page = 'landing'
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    show_logout_button()

    # ── Sidebar ────────────────────────────────────────────────────────────────

    with st.sidebar:
       st.markdown("---")
    st.header("⚙️ Config")

    scan_depth = st.select_slider(
        "Scan Depth",
        ["Quick", "Standard", "Deep", "Comprehensive"],
        value="Standard"
    )

    max_pages_per_domain = st.slider(
        "Pages per Domain",
        5, 30, 10
    )

    st.markdown("---")
    st.header("🤖 Intelligence Engine")

    engine_choice = st.radio(
        "Select Detection Engine",
        ["AI Based", "ML Features (Local)"],
        index=0
    )
    
    enable_ai = engine_choice == "AI Based"
    enable_ml = engine_choice == "ML Features (Local)"

    if st.session_state.scan_history:
        st.markdown("---")
        st.header("📊 History")

        st.markdown(f"""
        <div style="background:rgba(0,255,224,.05);
        border:1px solid rgba(0,255,224,.15);
        border-radius:10px;
        padding:12px 15px;
        font-family:'Space Mono',monospace;
        font-size:.73rem;
        color:#8898aa;">
        Total Scans:
        <span style="color:#00ffe0;font-weight:700;">
        {len(st.session_state.scan_history)}
        </span>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Clear History"):
            st.session_state.scan_history = []
            st.rerun()

    # ── Scan input ─────────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="scan-row">', unsafe_allow_html=True)
    c1, c2 = st.columns([4, 1])
    with c1:
        target_url = st.text_input(
            "Target URL or Domain",
            placeholder="example.com  or  https://example.com/page",
            help="Enter any URL — AI automatically extracts the domain"
        )
    with c2:
        st.markdown("<div style='height:26px'></div>", unsafe_allow_html=True)
        scan_button = st.button("⚡  Scan", type="primary", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)



    # ── Scan logic ─────────────────────────────────────────────────────────────
    if scan_button:
        if not target_url:
            st.warning("⚠️ Please enter a target URL or domain.")
            st.stop()

        pb  = st.progress(0)
        stx = st.empty()

        def status(msg, col="#00ffe0"):
            stx.markdown(
                f"<div style='font-family:Space Mono,monospace;font-size:.75rem;"
                f"color:{col};letter-spacing:.04em;padding:5px 0;'>⬡ {msg}</div>",
                unsafe_allow_html=True
            )

        try:
            status("Initializing domain recognition...")
            pb.progress(10)
            
            if enable_ai:
                orchestrator = GroqOrchestrator()
                domain_info = orchestrator.recognize_domain(target_url)
            else:
                orchestrator = None
                import urllib.parse
                t_url = target_url if '://' in target_url else 'http://' + target_url
                domain_info = {'domain': urllib.parse.urlparse(t_url).netloc.split(':')[0] or t_url, 'status': 'AI Disabled'}

            st.success(f"✅ Domain identified: **{domain_info['domain']}**")

            with st.expander("Domain Analysis", expanded=False):
                st.json(domain_info)

          
            status("Preparing target scan...")
            pb.progress(25)
            subdomains = [{ "url": target_url, "status": "Target"}]

             

            status(f"Running vulnerability analysis... (AI: {enable_ai}, ML: {enable_ml})")
            pb.progress(50)

            model_path = 'vulnerability_model.pkl' if enable_ml else None
            detector   = VulnerabilityDetector(
                enable_ai=enable_ai,
                max_pages=max_pages_per_domain,
                smart_crawl=True,
                model_path=model_path
            )

            # all_vulns = []
            # for idx, sub in enumerate(subdomains):
            #     pb.progress(50 + int(40*(idx+1)/len(subdomains)))
            #     status(f"Scanning {sub['url']}  ({idx+1}/{len(subdomains)})", "#8898aa")
            #     v = detector.scan_target(sub['url'], orchestrator)
            #     if v:
            #         all_vulns.extend(v)

            status(f"Scanning {target_url}", "#8898aa")

            all_vulns = detector.scan_target(target_url, orchestrator)
            if not all_vulns:
              all_vulns = []

            status("Generating AI security report...")
            pb.progress(95)

            final_report = None

            pb.progress(100)
            stx.empty()

            st.session_state.update({
                'scan_completed': True,
                'domain_info': domain_info,
                'subdomains': [],
                'vulnerabilities': all_vulns,
                'final_report': final_report,
            })
            st.session_state.scan_history.append({
                'timestamp': datetime.now().isoformat(),
                'domain': domain_info['domain'],
                'subdomains_count': len(subdomains),
                'vulnerabilities_count': len(all_vulns),
                'scanned_by': st.session_state.username
            })
            st.success("✅ Scan complete!")

        except Exception as e:
            st.error(f"❌ Scan failed: {e}")
            import traceback
            with st.expander("🔍 Error Details"):
                st.code(traceback.format_exc())

    # ── Results ────────────────────────────────────────────────────────────────
    if st.session_state.scan_completed:
        di    = st.session_state.domain_info
        subs  = st.session_state.subdomains
        vulns = st.session_state.vulnerabilities
        rep   = st.session_state.final_report



        if vulns:
            st.markdown('<br>', unsafe_allow_html=True)
            st.markdown('<div class="div-label"><span>// Vulnerabilities</span></div>', unsafe_allow_html=True)

            SEV_ORDER  = ['Critical','High','Medium','Low','Info']
            SEV_ICONS  = {'Critical':'🔴','High':'🟠','Medium':'🟡','Low':'🟢','Info':'⚪'}
            SEV_COLORS = {'Critical':'#ff2f6e','High':'#ff8c00','Medium':'#ffd700','Low':'#00ffe0','Info':'#8898aa'}

            groups = {s:[] for s in SEV_ORDER}
            for v in vulns:
                groups[v.get('severity','Info')].append(v)

            for sev in SEV_ORDER:
                if not groups[sev]: continue
                with st.expander(
                    f"{SEV_ICONS[sev]}  {sev}  —  {len(groups[sev])} finding{'s' if len(groups[sev])>1 else ''}",
                    expanded=(sev in ['Critical','High'])
                ):
                    for v in groups[sev]:
                        st.markdown(f"""
                        <div style="background:rgba(255,255,255,.025);
                            border:1px solid rgba(255,255,255,.06);
                            border-left:3px solid {SEV_COLORS[sev]};
                            border-radius:0 10px 10px 0;padding:16px 18px;margin-bottom:10px;">
                            <div style="display:flex;align-items:center;gap:12px;margin-bottom:10px;flex-wrap:wrap;">
                                <span style="font-weight:700;color:#dde6f0;font-size:.9rem;font-family:'Syne',sans-serif;">{v['type']}</span>
                                <span style="font-family:'Space Mono',monospace;font-size:.63rem;
                                    color:{SEV_COLORS[sev]};background:rgba(255,255,255,.04);
                                    border:1px solid rgba(255,255,255,.1);padding:2px 10px;border-radius:50px;">
                                    {v['confidence']}% confidence
                                </span>
                            </div>
                            <div style="font-family:'Space Mono',monospace;font-size:.73rem;color:#4e5f74;margin-bottom:9px;word-break:break-all;">{v['url']}</div>
                            <div style="font-size:.82rem;color:#8898aa;margin-bottom:6px;font-family:'Syne',sans-serif;">
                                <strong style="color:#c4c9d4;">Description:</strong> {v['description']}
                            </div>
                            <div style="font-size:.82rem;color:#8898aa;font-family:'Syne',sans-serif;">
                                <strong style="color:#c4c9d4;">Fix:</strong> {v['recommendation']}
                            </div>
                        </div>""", unsafe_allow_html=True)
                        if 'proof' in v:
                            st.code(v['proof'], language='http')

          
        # st.markdown('<div class="div-label"><span>// Export</span></div>', unsafe_allow_html=True)
        # ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        # d  = di['domain']
        # c1,c2,c3 = st.columns(3)
        # with c1:
        #     st.download_button("📥 JSON",     data=json.dumps(rep['json_report'],indent=2), file_name=f"scan_{d}_{ts}.json",  mime="application/json",  use_container_width=True)
        # with c2:
        #     st.download_button("📥 Markdown", data=rep['markdown_report'],                  file_name=f"report_{d}_{ts}.md",  mime="text/markdown",      use_container_width=True)
        # with c3:
        #     csv = "URL,Type,Severity,Confidence,Description\n" + "".join(
        #         f'"{v["url"]}","{v["type"]}","{v["severity"]}","{v["confidence"]}","{v["description"]}"\n'
        #         for v in vulns)
        #     st.download_button("📥 CSV",      data=csv,                                     file_name=f"vulns_{d}_{ts}.csv", mime="text/csv",           use_container_width=True)


        st.markdown('<div class="div-label"><span>// Export</span></div>', unsafe_allow_html=True)

        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        d  = di['domain']

        csv = "URL,Type,Severity,Confidence,Description\n" + "".join(
          f'"{v["url"]}","{v["type"]}","{v["severity"]}","{v["confidence"]}","{v["description"]}"\n'
          for v in vulns
          )

        st.download_button("📥 Download CSV",data=csv,file_name=f"vulns_{d}_{ts}.csv",mime="text/csv",use_container_width=True)
    # Footer
    st.markdown("""
    <div class="site-footer">
        Powered by <em>Groq Cloud AI</em> + <em>Machine Learning</em>
        &nbsp;·&nbsp; For authorized security testing only
    </div>""", unsafe_allow_html=True)