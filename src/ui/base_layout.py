import streamlit as st



def is_dark_mode() -> bool:
    try:
        theme = getattr(st.context, "theme", None)
        if theme is not None and getattr(theme, "type", None) == "dark":
            return True
    except Exception:
        pass
    return False


def style_background_home():
    dark = is_dark_mode()
    app_bg = "#161B3B" if dark else "#5865F2"
    card_bg = "#1F254D" if dark else "#E0E3FF"
    card_text = "#F1F5F9" if dark else "#1E293B"
    card_border = "#39437A" if dark else "transparent"

    st.markdown(f"""
        <style>
            .stApp {{
                background: {app_bg} !important;
            }}

            .stApp div[data-testid="stColumn"] {{
                background-color: {card_bg} !important;
                color: {card_text} !important;
                padding: 2.5rem !important;
                border-radius: 5rem !important;
                border: 1px solid {card_border} !important;
            }}

            .stApp div[data-testid="stColumn"] h1,
            .stApp div[data-testid="stColumn"] h2,
            .stApp div[data-testid="stColumn"] h3,
            .stApp div[data-testid="stColumn"] h4,
            .stApp div[data-testid="stColumn"] [data-testid="stMarkdownContainer"] p:not(button p) {{
                color: {card_text} !important;
            }}
        </style>
                """, unsafe_allow_html=True)


def style_background_dashboard():
    dark = is_dark_mode()
    dash_bg = "#0F1226" if dark else "#E0E3FF"

    st.markdown(f"""
        <style>
            .stApp {{
                background: {dash_bg} !important;
            }}
        </style>
                """, unsafe_allow_html=True)


def style_base_layout():
    dark = is_dark_mode()

    if dark:
        css_vars = """
            --snap-text-primary: #F1F5F9;
            --snap-text-muted: #CBD5E1;
            --snap-home-title-color: #F1F5F9;
            --snap-dash-title-color: #818CF8;
            --snap-home-footer-color: #E2E8F0;
            --snap-card-bg: #1B203D;
            --snap-card-border: #343C68;
            --snap-card-title: #F8FAFC;
            --snap-card-meta: #CBD5E1;
            --snap-code-bg: rgba(88, 101, 242, 0.25);
            --snap-code-text: #C7D2FE;
            --snap-stat-bg: rgba(235, 69, 158, 0.18);
            --snap-stat-text: #F8FAFC;
            --snap-tertiary-bg: #2E3663;
            --snap-tertiary-text: #F8FAFC;
            --snap-tertiary-border: 1px solid #4C5791;
        """
    else:
        css_vars = """
            --snap-text-primary: #1E293B;
            --snap-text-muted: #475569;
            --snap-home-title-color: #E0E3FF;
            --snap-dash-title-color: #5865F2;
            --snap-home-footer-color: #FFFFFF;
            --snap-card-bg: #FFFFFF;
            --snap-card-border: #1E293B;
            --snap-card-title: #1E293B;
            --snap-card-meta: #475569;
            --snap-code-bg: #E0E3FF;
            --snap-code-text: #4338CA;
            --snap-stat-bg: rgba(235, 69, 158, 0.10);
            --snap-stat-text: #1E293B;
            --snap-tertiary-bg: #111827;
            --snap-tertiary-text: #FFFFFF;
            --snap-tertiary-border: none;
        """

    st.markdown(f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

        :root {{
            {css_vars}
        }}

        #MainMenu, footer, header {{
            visibility: hidden;
        }}
        .block-container {{
            padding-top: 1.5rem !important;
        }}

        h1 {{
            font-family: 'Climate Crisis', sans-serif !important;
            font-size: 3.5rem !important;
            line-height: 1.1 !important;
            margin-bottom: 0rem !important;
        }}

        h2 {{
            font-family: 'Climate Crisis', sans-serif !important;
            font-size: 2rem !important;
            line-height: 0.9 !important;
            margin-bottom: 0rem !important;
        }}

        h3, h4, p {{
            font-family: 'Outfit', sans-serif;
        }}

        .snap-subject-card {{
            background: var(--snap-card-bg);
            color: var(--snap-card-title);
            border: 1px solid var(--snap-card-border);
            border-left: 8px solid #EB459E;
            padding: 25px;
            border-radius: 20px;
            margin-bottom: 20px;
        }}

        .snap-subject-title {{
            margin: 0;
            color: var(--snap-card-title) !important;
            font-size: 1.5rem;
        }}

        .snap-subject-meta {{
            color: var(--snap-card-meta) !important;
            margin: 10px 0;
        }}

        .snap-subject-code {{
            background: var(--snap-code-bg);
            color: var(--snap-code-text);
            padding: 2px 8px;
            border-radius: 5px;
            font-weight: 600;
        }}

        .snap-subject-stats {{
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
        }}

        .snap-subject-stat {{
            background: var(--snap-stat-bg);
            color: var(--snap-stat-text);
            padding: 5px 12px;
            border-radius: 12px;
            font-size: 0.9rem;
        }}

        div[data-testid="stButton"] button {{
            border-radius: 1.5rem !important;
            background-color: #5865F2 !important;
            color: #FFFFFF !important;
            padding: 10px 20px !important;
            border: none !important;
            transition: transform 0.25s ease-in-out !important;
        }}

        div[data-testid="stButton"] button[kind="secondary"] {{
            border-radius: 1.5rem !important;
            background-color: #EB459E !important;
            color: #FFFFFF !important;
            padding: 10px 20px !important;
            border: none !important;
            transition: transform 0.25s ease-in-out !important;
        }}

        div[data-testid="stButton"] button[kind="tertiary"] {{
            border-radius: 1.5rem !important;
            background-color: var(--snap-tertiary-bg) !important;
            color: var(--snap-tertiary-text) !important;
            padding: 10px 20px !important;
            border: var(--snap-tertiary-border) !important;
            transition: transform 0.25s ease-in-out !important;
        }}

        div[data-testid="stButton"] button p,
        div[data-testid="stButton"] button span {{
            color: inherit !important;
        }}

        div[data-testid="stButton"] button:hover:not(:disabled) {{
            transform: scale(1.05);
        }}

        div[data-testid="stButton"] button:disabled {{
            opacity: 0.45 !important;
            cursor: not-allowed !important;
            transform: none !important;
        }}
        </style>
                """, unsafe_allow_html=True)