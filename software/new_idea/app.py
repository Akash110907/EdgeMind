
import streamlit as st
import streamlit.components.v1 as components
import textwrap

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="EdgeMind | Intelligent Edge AI Platform",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. SESSION STATE
# ============================================================

if "page" not in st.session_state:
    st.session_state.page = "Overview"

if "theme" not in st.session_state:
    st.session_state.theme = "Light"

PAGES = [
    "Overview",
    "Live Monitor",
    "AI Analytics",
    "Event History",
    "Device Management",
    "Model Information"
]

# ============================================================
# 3. THEME CONFIGURATION
# ============================================================

if st.session_state.theme == "Light":
    C = {
        "bg": "#DDF3E3",
        "panel": "#FFFFFF",
        "panel_alt": "#F1F8F2",
        "text": "#17251B",
        "muted": "#526458",
        "border": "#C9DCCF",
        "accent": "#238B55",
        "accent_hover": "#176B3E",
        "accent_soft": "#E3F5E9",
        "sidebar": "#EAF6ED",
        "nav_active": "#D9F0E0",
        "nav_hover": "#E5F3E8",
        "shadow": "rgba(25, 60, 35, 0.06)"
    }
else:
    C = {
        "bg": "#25282C",
        "panel": "#30343A",
        "panel_alt": "#383D44",
        "text": "#FFFFFF",
        "muted": "#D1D5DB",
        "border": "#4A5058",
        "accent": "#75D69A",
        "accent_hover": "#91E5AE",
        "accent_soft": "#354B3D",
        "sidebar": "#202327",
        "nav_active": "#3D5144",
        "nav_hover": "#383D44",
        "shadow": "rgba(0, 0, 0, 0.16)"
    }

# ============================================================
# 4. CUSTOM CSS
# ============================================================

st.markdown(
    f"""
    <style>

    :root {{
        --bg: {C["bg"]};
        --panel: {C["panel"]};
        --panel-alt: {C["panel_alt"]};
        --text: {C["text"]};
        --muted: {C["muted"]};
        --border: {C["border"]};
        --accent: {C["accent"]};
        --accent-hover: {C["accent_hover"]};
        --accent-soft: {C["accent_soft"]};
        --sidebar: {C["sidebar"]};
        --nav-active: {C["nav_active"]};
        --nav-hover: {C["nav_hover"]};
        --shadow: {C["shadow"]};
    }}

    /* GLOBAL */

    .stApp {{
        background: var(--bg);
        color: var(--text);
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    .block-container {{
        max-width: 1500px;
        padding-top: 1.8rem;
        padding-bottom: 2rem;
    }}

    html, body, [class*="css"] {{
        font-family: Arial, Helvetica, sans-serif;
    }}

    /* TYPOGRAPHY */

    h1, h2, h3, h4, p, label {{
        color: var(--text) !important;
    }}

    h1 {{
        font-size: 1.85rem !important;
        font-weight: 750 !important;
        letter-spacing: -0.5px;
        margin-bottom: 0.35rem !important;
    }}

    h2 {{
        font-size: 1.45rem !important;
        font-weight: 720 !important;
    }}

    h3 {{
        font-size: 1.02rem !important;
        font-weight: 700 !important;
    }}

    p {{
        font-size: 0.9rem;
        line-height: 1.65;
    }}

    [data-testid="stCaptionContainer"] p {{
        color: var(--muted) !important;
        font-size: 0.82rem !important;
    }}

    /* SIDEBAR */

    [data-testid="stSidebar"] {{
        background: var(--sidebar);
        border-right: 1px solid var(--border);
    }}

    [data-testid="stSidebar"] > div:first-child {{
        padding-top: 1.5rem;
    }}

    [data-testid="stSidebar"] h3 {{
        font-size: 0.78rem !important;
        letter-spacing: 1.1px;
        margin-top: 1.4rem;
        margin-bottom: 0.9rem;
    }}

    .em-brand {{
        font-size: 1.75rem;
        font-weight: 800;
        letter-spacing: -0.9px;
        color: var(--text);
    }}

    .em-brand span {{
        color: var(--accent);
    }}

    .em-tagline {{
        font-size: 0.67rem;
        letter-spacing: 1.6px;
        font-weight: 700;
        color: var(--muted);
        margin-top: 5px;
    }}

    [data-testid="stSidebar"] button {{
        min-height: 43px;
        border-radius: 8px;
        font-size: 0.87rem;
        font-weight: 600;
        margin-bottom: 6px;
        border: 1px solid var(--border);
    }}

    [data-testid="stSidebar"] button p {{
        text-align: left;
        font-size: 0.87rem;
    }}

    [data-testid="stSidebar"] button[kind="primary"] {{
        background: var(--nav-active);
        color: var(--text);
        border: 1px solid var(--accent);
    }}

    [data-testid="stSidebar"] button[kind="secondary"] {{
        background: var(--panel);
        color: var(--text);
    }}

    [data-testid="stSidebar"] button:hover {{
        background: var(--nav-hover);
        border-color: var(--accent);
    }}

    /* HEADER */

    .em-header-brand {{
        font-size: 1.9rem;
        font-weight: 800;
        letter-spacing: -1px;
        color: var(--text);
    }}

    .em-header-brand span {{
        color: var(--accent);
    }}

    .em-header-tagline {{
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 1.7px;
        color: var(--muted);
        margin-top: 5px;
    }}

    .em-divider {{
        border: none;
        border-top: 1px solid var(--border);
        margin: 22px 0;
    }}

    /* INFORMATION CARDS */

    .em-panel {{
        width: 100%;
        min-height: 235px;
        height: auto;
        box-sizing: border-box;
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 21px;
        margin-bottom: 16px;
        box-shadow: 0 3px 12px var(--shadow);
        overflow: visible;
        overflow-wrap: anywhere;
    }}

    .em-panel-tall {{
        min-height: 320px;
    }}

    .em-panel-short {{
        min-height: 155px;
    }}

    .em-panel-title {{
        font-size: 1rem;
        font-weight: 700;
        line-height: 1.4;
        color: var(--text);
        margin-bottom: 15px;
    }}

    .em-panel-content {{
        font-size: 0.88rem;
        font-weight: 400;
        line-height: 1.65;
        color: var(--muted);
    }}

    .em-panel-content b {{
        font-weight: 700;
        color: var(--text);
    }}

    /* METRIC CARDS */

    .em-metric {{
        min-height: 125px;
        height: auto;
        box-sizing: border-box;
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 17px 19px;
        box-shadow: 0 3px 12px var(--shadow);
    }}

    .em-metric-title {{
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.45px;
        color: var(--muted);
        margin-bottom: 11px;
    }}

    .em-metric-value {{
        font-size: 1.55rem;
        font-weight: 750;
        line-height: 1.2;
        color: var(--text);
    }}

    .em-metric-note {{
        font-size: 0.74rem;
        color: var(--muted);
        margin-top: 7px;
        line-height: 1.45;
    }}

    /* STATUS */

    .em-status {{
        display: inline-block;
        background: var(--accent-soft);
        color: var(--accent);
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 5px 10px;
        font-size: 0.76rem;
        font-weight: 700;
    }}

    /* BUTTONS */

    .stButton button {{
        border-radius: 8px;
        font-size: 0.87rem;
        font-weight: 600;
        min-height: 40px;
    }}

    .stButton button[kind="primary"] {{
        background: var(--accent);
        color: #FFFFFF;
        border: 1px solid var(--accent);
    }}

    .stButton button[kind="primary"]:hover {{
        background: var(--accent-hover);
        border-color: var(--accent-hover);
    }}

    .stButton button[kind="secondary"] {{
        background: var(--panel);
        color: var(--text);
        border: 1px solid var(--border);
    }}

    /* THEME SELECTOR */

    [data-testid="stRadio"] label {{
        font-size: 0.83rem !important;
        font-weight: 600 !important;
    }}

    /* FOOTER */

    .em-footer {{
        border-top: 1px solid var(--border);
        margin-top: 32px;
        padding-top: 16px;
        text-align: center;
        color: var(--muted);
        font-size: 0.76rem;
        line-height: 1.7;
    }}

    /* RESPONSIVE */

    @media (max-width: 900px) {{
        .block-container {{
            padding-left: 1rem;
            padding-right: 1rem;
        }}

        .em-panel {{
            min-height: 200px;
        }}

        .em-panel-tall {{
            min-height: 260px;
        }}
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# ============================================================
# 5. SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="em-brand">✦ Edge<span>Mind</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="em-tagline">INTELLIGENT EDGE AI PLATFORM</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### WORKSPACE NAVIGATION")

    for page_name in PAGES:

        active = st.session_state.page == page_name

        if st.button(
            page_name,
            key=f"nav_{page_name}",
            use_container_width=True,
            type="primary" if active else "secondary"
        ):
            st.session_state.page = page_name
            st.rerun()

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.markdown(
        '<span class="em-status">● Dashboard Online</span>',
        unsafe_allow_html=True
    )

    st.caption("ESP32-S3: Awaiting device")

    st.divider()

    st.caption("EdgeMind Prototype | 2026–27")

# ============================================================
# 6. HEADER AND DIGITAL CLOCK
# ============================================================

header_left, header_clock, header_theme = st.columns(
    [4, 1.7, 1.6],
    vertical_alignment="center"
)

with header_left:

    st.markdown(
        """
        <div class="em-header-brand">✦ Edge<span>Mind</span></div>
        <div class="em-header-tagline">
            INTELLIGENT EDGE AI PLATFORM
        </div>
        """,
        unsafe_allow_html=True
    )

with header_clock:

    clock_html = f"""
    <div style="text-align:center;font-family:Arial;padding:5px;">
        <div id="em-clock"
             style="font-size:23px;font-weight:750;
                    color:{C["text"]};letter-spacing:0.5px;">
            --:--:--
        </div>
        <div id="em-date"
             style="font-size:11px;margin-top:5px;
                    color:{C["muted"]};">
            Loading date...
        </div>
    </div>

    <script>
    function updateEdgeMindClock() {{
        const now = new Date();

        document.getElementById("em-clock").textContent =
            now.toLocaleTimeString("en-IN", {{
                hour: "2-digit",
                minute: "2-digit",
                second: "2-digit",
                hour12: true
            }});

        document.getElementById("em-date").textContent =
            now.toLocaleDateString("en-IN", {{
                weekday: "short",
                day: "2-digit",
                month: "short",
                year: "numeric"
            }});
    }}

    updateEdgeMindClock();
    setInterval(updateEdgeMindClock, 1000);
    </script>
    """

    components.html(clock_html, height=58)

with header_theme:

    st.caption("APPEARANCE")

    selected_theme = st.radio(
        "Theme",
        ["Light", "Dark"],
        index=0 if st.session_state.theme == "Light" else 1,
        horizontal=True,
        label_visibility="collapsed",
        key="theme_selector"
    )

    if selected_theme != st.session_state.theme:
        st.session_state.theme = selected_theme
        st.rerun()

st.markdown(
    '<hr class="em-divider">',
    unsafe_allow_html=True
)

# ============================================================
# 7. REUSABLE DISPLAY FUNCTIONS
# ============================================================

def section_heading(title, description=None):

    st.markdown(f"# {title}")

    if description:
        st.caption(description)


def metric_card(title, value, note):

    st.markdown(
        textwrap.dedent(f"""
        <div class="em-metric">
            <div class="em-metric-title">{title}</div>
            <div class="em-metric-value">{value}</div>
            <div class="em-metric-note">{note}</div>
        </div>
        """).strip(),
        unsafe_allow_html=True
    )


def information_panel(title, content, size="normal"):

    size_class = ""

    if size == "tall":
        size_class = "em-panel-tall"
    elif size == "short":
        size_class = "em-panel-short"

    # Remove common indentation from multiline HTML.
    # This prevents Streamlit from interpreting HTML as a code block.
    content = textwrap.dedent(content).strip()

    panel_html = f"""
    <div class="em-panel {size_class}">
        <div class="em-panel-title">{title}</div>
        <div class="em-panel-content">
            {content}
        </div>
    </div>
    """

    st.markdown(
        textwrap.dedent(panel_html).strip(),
        unsafe_allow_html=True
    )


# ============================================================
# 8. OVERVIEW PAGE
# ============================================================

if st.session_state.page == "Overview":

    section_heading(
        "EdgeMind Overview",
        "Your intelligent on-device audio AI monitoring workspace."
    )

    st.write("")

    col1, col2, col3, col4 = st.columns(4, gap="medium")

    with col1:
        metric_card(
            "DEVICE STATUS",
            "Offline",
            "Waiting for ESP32-S3"
        )

    with col2:
        metric_card(
            "AI CLASSES",
            "04",
            "Configured classification classes"
        )

    with col3:
        metric_card(
            "MODEL STATUS",
            "Ready",
            "Device integration pending"
        )

    with col4:
        metric_card(
            "DETECTED EVENTS",
            "00",
            "No inference events received"
        )

    st.write("")

    left, right = st.columns(2, gap="medium")

    with left:

        information_panel(
            "Classification Categories",
            """
            <b>START</b><br>
            Start command recognition.<br><br>

            <b>STOP</b><br>
            Stop command recognition.<br><br>

            <b>HELP</b><br>
            Help command recognition.<br><br>

            <b>BACKGROUND NOISE</b><br>
            Environmental audio classification.
            """,
            size="tall"
        )

    with right:

        information_panel(
            "Device Information",
            """
            <b>Development Board:</b> ESP32-S3<br><br>
            <b>Microphone:</b> INMP441<br><br>
            <b>Interface:</b> I2S<br><br>
            <b>Sample Rate:</b> 16,000 Hz<br><br>
            <b>Audio Input:</b> Mono
            """,
            size="tall"
        )

    left, right = st.columns(2, gap="medium")

    with left:

        information_panel(
            "Audio Processing Pipeline",
            """
            Audio Input → I2S Microphone<br><br>
            MFCC Feature Extraction<br><br>
            TinyML Model → Classification Result
            """
        )

    with right:

        information_panel(
            "System Activity",
            """
            No live device activity is available yet.<br><br>
            Actual system information will appear here
            after device integration.
            """
        )

# ============================================================
# 9. LIVE MONITOR PAGE
# ============================================================

elif st.session_state.page == "Live Monitor":

    section_heading(
        "Live Monitor",
        "Monitor incoming audio and on-device classification results."
    )

    st.write("")

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        metric_card(
            "DEVICE CONNECTION",
            "Offline",
            "Awaiting ESP32-S3"
        )

    with col2:
        metric_card(
            "CURRENT PREDICTION",
            "--",
            "No inference received"
        )

    with col3:
        metric_card(
            "CONFIDENCE",
            "--",
            "No prediction data"
        )

    st.write("")

    information_panel(
        "Live Audio Monitoring",
        """
        The live monitoring interface is ready for device integration.<br><br>
        Actual prediction results will be displayed here
        after the ESP32-S3 begins sending inference data.
        """,
        size="tall"
    )

    information_panel(
        "Expected Classification Output",
        """
        START &nbsp; | &nbsp; STOP &nbsp; | &nbsp; HELP
        &nbsp; | &nbsp; BACKGROUND NOISE
        """
    )

    st.info("No live device data is currently being received.")

# ============================================================
# 10. AI ANALYTICS PAGE
# ============================================================

elif st.session_state.page == "AI Analytics":

    section_heading(
        "AI Analytics",
        "Analyse audio classification statistics and model performance."
    )

    st.write("")

    information_panel(
        "Prediction Analytics",
        """
        Prediction charts and confidence statistics will be populated
        when actual inference data becomes available.
        """,
        size="short"
    )

    left, right = st.columns(2, gap="medium")

    with left:

        information_panel(
            "Classification Distribution",
            """
            START, STOP, HELP and BACKGROUND NOISE
            prediction distribution will be displayed here.
            """,
            size="tall"
        )

    with right:

        information_panel(
            "Model Confidence",
            """
            Confidence trends and prediction statistics
            will be displayed after device integration.
            """,
            size="tall"
        )

    information_panel(
        "Model Performance",
        """
        Accuracy, inference time and other performance metrics
        will be added using measured prototype data.
        """
    )

# ============================================================
# 11. EVENT HISTORY PAGE
# ============================================================

elif st.session_state.page == "Event History":

    section_heading(
        "Event History",
        "Review previously detected audio classification events."
    )

    st.write("")

    information_panel(
        "Event Records",
        """
        No event records are available yet.<br><br>
        Classification events will appear here after
        the device starts sending actual inference results.
        """,
        size="tall"
    )

    st.info("Event history is currently empty.")

# ============================================================
# 12. DEVICE MANAGEMENT PAGE
# ============================================================

elif st.session_state.page == "Device Management":

    section_heading(
        "Device Management",
        "Manage and monitor your EdgeMind hardware configuration."
    )

    st.write("")

    left, right = st.columns(2, gap="medium")

    with left:

        information_panel(
            "Hardware Configuration",
            """
            <b>Development Board:</b> ESP32-S3<br><br>
            <b>Microphone:</b> INMP441<br><br>
            <b>Interface:</b> I2S<br><br>
            <b>Audio Channels:</b> Mono
            """,
            size="tall"
        )

    with right:

        information_panel(
            "Connectivity",
            """
            <b>Wi-Fi:</b> Planned<br><br>
            <b>Bluetooth:</b> Planned<br><br>
            <b>Device Communication:</b> Pending integration<br><br>
            <b>Connection Status:</b> Offline
            """,
            size="tall"
        )

    information_panel(
        "Device Integration",
        """
        This section will support device connection information,
        firmware details and communication status once the
        ESP32-S3 integration is completed.
        """,
        size="short"
    )

# ============================================================
# 13. MODEL INFORMATION PAGE
# ============================================================

elif st.session_state.page == "Model Information":

    section_heading(
        "Model Information",
        "Technical specifications of the EdgeMind TinyML audio model."
    )

    st.write("")

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        metric_card(
            "MODEL TYPE",
            "CNN",
            "Audio classification model"
        )

    with col2:
        metric_card(
            "INPUT FEATURES",
            "13 × 63",
            "MFCC feature dimensions"
        )

    with col3:
        metric_card(
            "SAMPLE RATE",
            "16 kHz",
            "Mono audio input"
        )

    st.write("")

    left, right = st.columns(2, gap="medium")

    with left:

        information_panel(
            "Feature Extraction Configuration",
            """
            <b>Feature:</b> MFCC<br><br>
            <b>Sample Rate:</b> 16,000 Hz<br><br>
            <b>Audio Window:</b> 2 seconds<br><br>
            <b>FFT Size:</b> 2048<br><br>
            <b>Hop Length:</b> 512<br><br>
            <b>MFCC Coefficients:</b> 13<br><br>
            <b>MFCC Frames:</b> 63
            """,
            size="tall"
        )

    with right:

        information_panel(
            "Classification Labels",
            """
            <b>01 — START</b><br><br>
            <b>02 — STOP</b><br><br>
            <b>03 — HELP</b><br><br>
            <b>04 — BACKGROUND NOISE</b>
            """,
            size="tall"
        )

    information_panel(
        "Processing Architecture",
        """
        Audio Capture → MFCC Extraction → CNN Model
        → Local Classification → Prediction Output
        """
    )

# ============================================================
# 14. FOOTER
# ============================================================

st.markdown(
    """
    <div class="em-footer">
        ✦ EdgeMind Intelligent Edge AI Platform
        <br>
        ESP32-S3 On-Chip Edge AI Processing
        | Vishvakarma Awards 2026–27
    </div>
    """,
    unsafe_allow_html=True
)
