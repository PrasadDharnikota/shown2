"""
Login Page — AI POWERED Security Dashboard
Converted from login.html. Matches existing login.py style/patterns.
Additions:
  - "← Back to Home" button on login + register pages
  - Warning banner when user lands directly on login (not via landing CTA)
  - Full mobile responsiveness
"""
import streamlit as st
import hashlib
import json
import os
from datetime import datetime

DEFAULT_USERS = {
    "admin": {
        "password": "21232f297a57a5a743894a0e4a801fc3",  # md5("admin")
        "role": "admin",
        "name": "Administrator",
    },
    "demo": {
        "password": "fe01ce2a7fbac8fafaed7c982a04e229",  # md5("demo")
        "role": "user",
        "name": "Demo User",
    },
}


def hash_password(p: str) -> str:
    return hashlib.md5(p.encode()).hexdigest()

 

def load_users() -> dict:
    if os.path.exists("users.json"):
        try:
            with open("users.json") as f:
                return json.load(f)  # this will return json file in the formate of dictionary 
        except Exception:
            pass
    return DEFAULT_USERS.copy()





def save_user(username: str, password: str, role: str = "user", name: str = "") -> bool:
    users = load_users()
    
    users[username] = {
        "password": hash_password(password),
        "role": role,
        "name": name or username,
    }
    try:
        with open("users.json", "w") as f:
            json.dump(users, f, indent=2)
        return True
    except Exception:
        return False




def verify_credentials(username: str, password: str):
    users = load_users()
    if username in users and users[username]["password"] == hash_password(password):
        return True, users[username]
    return False, None


# ── Shared CSS ────────────────────────────────────────────────────────────────





AUTH_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;700;800&display=swap');

/* FORCE DARK & PREMIUM BACKGROUND */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"], .stApp, .main,
[data-testid="stMain"], [data-testid="stHeader"] {
    background-color: #0b0f19 !important;
    background: radial-gradient(circle at 15% 50%, rgba(59, 130, 246, 0.08), transparent 25%),
                radial-gradient(circle at 85% 30%, rgba(99, 102, 241, 0.08), transparent 25%),
                #0b0f19 !important;
    color: #e2e8f0 !important;
    font-family: 'Inter', sans-serif !important;
}
#MainMenu, header, footer,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] { display: none !important; }

.block-container {
    padding: 0 20px !important;
    max-width: 1620px !important;
    margin: auto !important;
}

/* ── BACK TO HOME BUTTON (top-left) ── */
.back-home-bar {
    position: relative; z-index: 10;
    padding: 18px 0 0 4px;
    margin-bottom: -8px;
}

div.back-home-btn button {
    background: rgba(255, 255, 255, 0.03) !important;
    color: #94a3b8 !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 50px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    font-size: .75rem !important;
    letter-spacing: .05em !important;
    padding: 8px 20px !important;
    height: 38px !important;
    transition: all .25s ease !important;
    backdrop-filter: blur(8px);
}
div.back-home-btn button:hover {
    background: rgba(255, 255, 255, 0.08) !important;
    border-color: rgba(255, 255, 255, 0.2) !important;
    color: #ffffff !important;
    transform: translateX(-3px) !important;
}

/* ── DIRECT LOGIN WARNING BANNER ── */
.direct-login-warning {
    position: relative; z-index: 5;
    background: rgba(245, 158, 11, 0.05);
    border: 1px solid rgba(245, 158, 11, 0.2);
    border-radius: 12px;
    padding: 13px 18px;
    margin: 10px 0 0;
    font-family: 'Inter', sans-serif;
    font-size: .8rem;
    color: #fbbf24;
    display: flex;
    align-items: center;
    gap: 10px;
    backdrop-filter: blur(10px);
}
.direct-login-warning .warn-icon {
    font-size: 1.1rem;
    flex-shrink: 0;
}

/* ── MAIN CARD (GLASSMORPHISM) ── */
.auth-card {
    position: relative; z-index: 1;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 24px;
    padding: 44px 42px 40px;
    margin-top: 24px;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3), inset 0 1px 0 rgba(255,255,255,0.05);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
}

/* logo */
.auth-logo {
    display: flex; align-items: center; justify-content: center;
    gap: 10px; margin-bottom: 24px;
}
.auth-logo-icon {
    font-size: 1.8rem; color: #3b82f6;
    background: -webkit-linear-gradient(45deg, #3b82f6, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.auth-logo-text {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.1rem; font-weight: 800;
    letter-spacing: 0.05em; color: #f8fafc;
}
.auth-eyebrow {
    font-family: 'Inter', sans-serif; font-weight: 600;
    font-size: 0.65rem; letter-spacing: 0.15em;
    text-transform: uppercase; color: #8b5cf6;
    display: block; text-align: center; margin-bottom: 8px;
}
.auth-title {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1.7rem !important; font-weight: 700 !important;
    color: #f8fafc !important; letter-spacing: -0.02em;
    text-align: center; margin: 0 0 8px;
}
.auth-sub {
    color: #94a3b8 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.85rem !important; text-align: center; margin-bottom: 0;
}

/* ── INPUTS ── */
.stTextInput label {
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.75rem !important; color: #cbd5e1 !important;
    margin-bottom: 4px !important;
}
.stTextInput > div > div > input {
    background: rgba(15, 23, 42, 0.6) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 12px !important;
    color: #f8fafc !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important;
    padding: 14px 16px !important;
    transition: all 0.2s ease !important;
    box-shadow: inset 0 2px 4px 0 rgba(0, 0, 0, 0.06) !important;
}
.stTextInput > div > div > input::placeholder { color: #64748b !important; }
.stTextInput > div > div > input:focus {
    border-color: #3b82f6 !important;
    background: rgba(15, 23, 42, 0.8) !important;
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15) !important;
    outline: none !important;
}

/* ── CHECKBOX ── */
.stCheckbox label {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.8rem !important; color: #94a3b8 !important;
}
.stCheckbox [data-baseweb="checkbox"] { gap: 8px !important; }

/* ── BUTTON SYSTEM ── */
div.auth-primary-btn button,
.stFormSubmitButton button {
    height: 48px !important;
    border-radius: 12px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: .85rem !important;
    font-weight: 700 !important;
    transition: all .2s ease !important;
    border: none !important;
}

div.auth-primary-btn button {
    background: linear-gradient(135deg, #3b82f6, #6366f1) !important;
    color: #ffffff !important;
    box-shadow: 0 4px 12px rgba(59, 130, 246, 0.25), inset 0 1px 0 rgba(255, 255, 255, 0.2);
}
div.auth-primary-btn button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 16px rgba(59, 130, 246, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.25);
}
div.auth-primary-btn button:active {
    transform: translateY(0) !important;
}

div.auth-secondary-btn button {
    background: rgba(255, 255, 255, 0.05) !important;
    color: #e2e8f0 !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}
div.auth-secondary-btn button:hover {
    background: rgba(255, 255, 255, 0.08) !important;
    border-color: rgba(255, 255, 255, 0.2) !important;
    color: #ffffff !important;
}

/* ── ALERTS ── */
.stAlert {
    border-radius: 12px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.85rem !important; border: 1px solid rgba(255,255,255,0.05) !important;
    background: rgba(255,255,255,0.02) !important;
    backdrop-filter: blur(10px) !important;
}

/* ── DEMO CREDENTIALS CARD ── */
.auth-demo {
    margin-top: 24px;
    padding: 18px 20px;
    border-radius: 16px;
    background: rgba(15, 23, 42, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.04);
}
.auth-demo-lbl {
    font-family: 'Inter', sans-serif; font-weight: 600;
    font-size: .65rem; letter-spacing: .08em;
    text-transform: uppercase; color: #64748b;
}
.auth-demo-row {
    display: flex; justify-content: space-between;
    margin-top: 14px; gap: 12px; flex-wrap: wrap;
}
.auth-cred-label {
    font-family: 'Inter', sans-serif; font-weight: 500;
    font-size: .75rem; color: #94a3b8; margin-bottom: 6px;
}
.auth-cred-chip {
    display: inline-block; padding: 6px 14px;
    border-radius: 8px; font-family: 'Inter', monospace;
    font-size: .75rem; border: 1px solid;
}
.chip-cyan   { background: rgba(59, 130, 246, 0.1); border-color: rgba(59, 130, 246, 0.2); color: #93c5fd; }
.chip-purple { background: rgba(139, 92, 246, 0.1); border-color: rgba(139, 92, 246, 0.2); color: #c4b5fd; }

/* ── SECURITY SIDE PANEL (GLASSMORPHISM) ── */
.auth-side-panel {
    position: relative; z-index: 1;
    background: rgba(255, 255, 255, 0.015);
    border: 1px solid rgba(255, 255, 255, 0.04);
    border-radius: 24px; padding: 42px 36px; margin-top: 24px;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2), inset 0 1px 0 rgba(255,255,255,0.03);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
}
.side-badge-icon  { font-size: 2.2rem; text-align: center; margin-bottom: 16px; }
.side-badge-title { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.1rem; font-weight: 700; text-align: center; color: #f8fafc; margin-bottom: 8px; }
.side-badge-text  { text-align: center; font-family: 'Inter', sans-serif; font-size: .85rem; color: #94a3b8; margin-bottom: 28px; line-height: 1.6; }
.side-feature     { display: flex; align-items: center; gap: 12px; margin-bottom: 16px; font-family: 'Inter', sans-serif; font-size: .85rem; color: #cbd5e1; }
.side-feature-dot { width: 6px; height: 6px; border-radius: 50%; background: #3b82f6; box-shadow: 0 0 10px rgba(59, 130, 246, 0.6); flex-shrink: 0; }

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background: rgba(15, 23, 42, 0.95) !important;
    backdrop-filter: blur(20px) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.05) !important;
}
[data-testid="stSidebar"] * { font-family: 'Inter', sans-serif !important; }
[data-testid="stSidebar"] label { color: #94a3b8 !important; font-size: 0.85rem !important; }
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
    color: #f8fafc !important; font-size: 0.8rem !important;
    font-weight: 700 !important; letter-spacing: 0.05em !important;
    text-transform: uppercase !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}
[data-testid="stSidebar"] hr { border-color: rgba(255, 255, 255, 0.05) !important; }

/* ══════════════════════════════════════════
   MOBILE RESPONSIVE OVERRIDES
══════════════════════════════════════════ */
@media (max-width: 768px) {
    .block-container { padding: 0 16px !important; }

    .auth-card {
        padding: 32px 24px 28px !important;
        margin-top: 16px !important;
        border-radius: 20px !important;
    }
    .auth-title { font-size: 1.4rem !important; }

    .auth-side-panel {
        margin-top: 16px !important;
        padding: 28px 20px !important;
        border-radius: 20px !important;
    }
    
    .stTextInput > div > div > input { padding: 12px 14px !important; }
    div.auth-primary-btn button { height: 44px !important; }
    div.auth-secondary-btn button { height: 44px !important; }
}

@media (max-width: 480px) {
    .auth-card { padding: 24px 16px 20px !important; }
    .auth-title { font-size: 1.25rem !important; }
    .auth-demo  { padding: 16px !important; }
    .auth-demo-row { flex-direction: column; gap: 12px; }
}
</style>
"""


# ── Login page 
def show_login_page():
    st.markdown(AUTH_CSS, unsafe_allow_html=True)


# ── Back to Home button (top row) 

    st.markdown('<div class="back-home-bar">', unsafe_allow_html=True)
    
    back_col, _ = st.columns([1, 5])
    with back_col:
        st.markdown('<div class="back-home-btn">', unsafe_allow_html=True)
        go_home = st.button("← Home", key="login_go_home", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if go_home:
        st.session_state.page = 'landing'
        st.session_state.show_register = False
        st.rerun()

    # ── Direct-login warning banner ───────────────────────────────────────────
    if st.session_state.get("direct_login_attempt"):
        st.markdown("""
        <div class="direct-login-warning">
            <span class="warn-icon">⚠</span>
            You navigated directly to the login page. Please sign in to access
            the scanner dashboard, or &nbsp;<strong>return home</strong>&nbsp; to explore the platform first.
        </div>
        """, unsafe_allow_html=True)

    # Two-column layout: form left, security panel right
    form_col, gap_col, side_col = st.columns([1.1, 0.06, 0.9])

    # ── LEFT: Login form ──────────────────────────────────────────────────────
    with form_col:
        st.markdown("""
        <div class="auth-card">
            <div class="auth-logo">
                <span class="auth-logo-icon">◈</span>
                <span class="auth-logo-text">AI Powered</span>
            </div>
            <span class="auth-eyebrow">// Access Control</span>
            <h1 class="auth-title">Authenticate</h1>
            <p class="auth-sub">Sign in to access the security dashboard</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

        with st.form("login_form", clear_on_submit=False):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            remember = st.checkbox("Remember me")
            st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

            c1, c2 = st.columns(2)
            with c1:
                st.markdown('<div class="auth-primary-btn">', unsafe_allow_html=True)
                sign_in = st.form_submit_button("⚡  Authenticate", use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)
            with c2:
                st.markdown('<div class="auth-secondary-btn">', unsafe_allow_html=True)
                go_reg = st.form_submit_button("✦  Register", use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)

        # Demo credentials box
        st.markdown("""
        <div class="auth-demo">
            <span class="auth-demo-lbl">// Quick Demo Access</span>
            <div class="auth-demo-row">
                <div>
                    <div class="auth-cred-label">Admin</div>
                    <span class="auth-cred-chip chip-cyan">admin / admin</span>
                </div>
                <div>
                    <div class="auth-cred-label">Demo User</div>
                    <span class="auth-cred-chip chip-purple">demo / demo</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── RIGHT: Security side panel ────────────────────────────────────────────
    with side_col:
        st.markdown("""
        <div class="auth-side-panel">
            <div class="side-badge-icon">🛡️</div>
            <p class="side-badge-title">Secure Authentication</p>
            <p class="side-badge-text">
                Your credentials are encrypted and protected with
                military-grade security protocols.
            </p>
            <div class="side-feature">
                <div class="side-feature-dot"></div>
                AI-powered threat detection
            </div>
            <div class="side-feature">
                <div class="side-feature-dot"></div>
                Real-time vulnerability scanning
            </div>
            <div class="side-feature">
                <div class="side-feature-dot"></div>
                Comprehensive security reports
            </div>
            <div class="side-feature">
                <div class="side-feature-dot"></div>
                Multi-layer encryption protocols
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Form handlers ─────────────────────────────────────────────────────────
    if sign_in:
        if not username or not password:
            st.warning("⚠️ Both username and password are required.")
        else:
            valid, info = verify_credentials(username, password)
            if valid:
                st.session_state.authenticated = True
                st.session_state.username = username
                st.session_state.user_info = info
                st.session_state.login_time = datetime.now().isoformat()
                st.session_state.direct_login_attempt = False
                if remember:
                    st.session_state.remember_me = True
                st.success(f"✅ Access granted — welcome, {info['name']}!")
                st.balloons()
                st.rerun()
            else:
                st.error("❌ Authentication failed. Invalid credentials.")

    if go_reg:
        st.session_state.show_register = True
        st.rerun()


# ── Register page ─────────────────────────────────────────────────────────────
def show_register_page():
    st.markdown(AUTH_CSS, unsafe_allow_html=True)

    # ── Back to Home button ───────────────────────────────────────────────────
    st.markdown('<div class="back-home-bar">', unsafe_allow_html=True)
    back_col, _ = st.columns([1, 5])
    with back_col:
        st.markdown('<div class="back-home-btn">', unsafe_allow_html=True)
        go_home_reg = st.button("← Home", key="reg_go_home", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if go_home_reg:
        st.session_state.page = 'landing'
        st.session_state.show_register = False
        st.rerun()

    _, col, _ = st.columns([1, 1.1, 1])
    with col:
        st.markdown("""
        <div class="auth-card">
            <div class="auth-logo">
                <span class="auth-logo-icon">◈</span>
                <span class="auth-logo-text">AI Powered</span>
            </div>
            <span class="auth-eyebrow">// Create Account</span>
            <h1 class="auth-title">New Account</h1>
            <p class="auth-sub">Join the AI security platform</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

        with st.form("register_form", clear_on_submit=False):
            new_u  = st.text_input("Username",         placeholder="Choose a username")
            new_n  = st.text_input("Full Name",         placeholder="Your full name")
            new_p  = st.text_input("Password",          type="password", placeholder="Choose a strong password")
            conf_p = st.text_input("Confirm Password",  type="password", placeholder="Repeat your password")
            st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

            c1, c2 = st.columns(2)
            with c1:
                st.markdown('<div class="auth-primary-btn">', unsafe_allow_html=True)
                create = st.form_submit_button("✅  Create Account", use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)
            with c2:
                st.markdown('<div class="auth-secondary-btn">', unsafe_allow_html=True)
                back = st.form_submit_button("← Back to Login", use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)

    if create:
        if not new_u or not new_p:
            st.error("❌   Username and password are required.")
        elif len(new_p) < 4:
            st.error("❌   Password must be at least 4 characters.")
        elif new_p != conf_p:
            st.error("❌   Passwords do not match.")
        elif new_u in load_users():
            st.error("❌ Username already taken.")
        elif save_user(new_u, new_p, "user", new_n):
            st.success("✅ Account created! Sign in with your new credentials.")
            st.session_state.show_register = False
            st.balloons()
            st.rerun()
        else:
            st.error("❌ Could not save account. Check file permissions.")

    if back:
        st.session_state.show_register = False
        st.rerun()


# ── Sidebar session panel + sign-out button ───────────────────────────────────
def show_logout_button():
    with st.sidebar:
        name = st.session_state.user_info.get("name", "")
        role = st.session_state.user_info.get("role", "")

        st.markdown(f"""
        <div style="
            background: rgba(0,240,255,0.04);
            border: 1px solid rgba(0,240,255,0.13);
            border-radius: 12px; padding: 16px 18px; margin-bottom: 6px;
            font-family: 'Orbitron', monospace;">
            <div style="font-family:'Share Tech Mono',monospace;font-size:.56rem;
                letter-spacing:.18em;text-transform:uppercase;color:#00f0ff;margin-bottom:10px;">
                // Session
            </div>
            <div style="font-weight:700;color:#c9d6e3;font-size:.92rem;">{name}</div>
            <span style="
                display:inline-block;margin-top:7px;
                background:rgba(100,0,255,.12);border:1px solid rgba(140,80,255,.28);
                color:#a88fff;font-family:'Share Tech Mono',monospace;font-size:.62rem;
                padding:3px 10px;border-radius:50px;letter-spacing:.06em;text-transform:uppercase;">
                {role}
            </span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <style>
        div.logout-btn > button {
            background: rgba(239, 68, 68, 0.1) !important;
            color: #fca5a5 !important;
            border: 1px solid rgba(239, 68, 68, 0.2) !important;
            border-radius: 12px !important;
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            font-weight: 700 !important; font-size: .8rem !important;
            width: 100% !important; transition: all .2s ease !important;
        }
        div.logout-btn > button:hover {
            background: rgba(239, 68, 68, 0.2) !important;
            border-color: rgba(239, 68, 68, 0.4) !important;
            color: #fee2e2 !important;
        }
        </style>
        """, unsafe_allow_html=True)

        st.markdown('<div class="logout-btn">', unsafe_allow_html=True)
        if st.button("⏻  Sign Out", use_container_width=True):
            for k in ["authenticated", "username", "user_info", "login_time", "remember_me"]:
                st.session_state.pop(k, None)
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)


# ── Entry-point router ────────────────────────────────────────────────────────
def auth_gate() -> bool:
    """
    Call this at the top of your main app.py.
    Returns True when the user is authenticated and the app should render.

    Usage:
        from login_page import auth_gate, show_logout_button
        if not auth_gate():
            st.stop()
        show_logout_button()
        # ... rest of your app
    """
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if not st.session_state.authenticated:
        # Flag that this is a direct login attempt (not from landing CTA)
        if "page" not in st.session_state or st.session_state.page == "login":
            st.session_state.setdefault("direct_login_attempt", True)

        if st.session_state.get("show_register"):
            show_register_page()
        else:
            show_login_page()
        return False

    return True