
import streamlit as st


def header_home():

    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown("""
        <style>
            .snap-logo-home {
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                margin-bottom: 30px;
                margin-top: 30px;
                width: 100%;
            }
            .snap-logo-home-title {
                text-align: center;
                color: var(--snap-home-title-color, #E0E3FF);
                white-space: nowrap;
                word-break: keep-all;
                overflow-wrap: normal;
                flex-shrink: 0;
                margin: 0;
                padding: 0;
            }
            @media (max-width: 640px) {
                .snap-logo-home-title {
                    font-size: clamp(1.8rem, 11vw, 3.5rem) !important;
                }
            }
        </style>
    """, unsafe_allow_html=True)

    st.markdown(f"""
        <div class="snap-logo-home">
            <img src='{logo_url}' style='height:100px; flex-shrink:0;' />
            <h1 class="snap-logo-home-title">SNAP<br/>CLASS</h1>
        </div>
                """, unsafe_allow_html=True)


def header_dashboard():

    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown("""
        <style>
            .snap-logo-dashboard {
                display: flex;
                flex-direction: row;
                flex-wrap: nowrap;
                align-items: center;
                justify-content: center;
                gap: 5px;
                width: max-content;
                max-width: none;
                margin: 0 auto;
            }
            .snap-logo-dashboard-title {
                text-align: left;
                color: var(--snap-dash-title-color, #5865F2);
                white-space: nowrap;
                word-break: keep-all;
                overflow-wrap: normal;
                flex-shrink: 0;
                margin: 0;
                padding: 0;
            }
            @media (max-width: 900px) {
                .snap-logo-dashboard-title {
                    font-size: clamp(1.1rem, 4.2vw, 2rem) !important;
                }
            }
            @media (max-width: 640px) {
                .snap-logo-dashboard {
                    max-width: 100%;
                }
                .snap-logo-dashboard-title {
                    font-size: clamp(1.1rem, 7vw, 2rem) !important;
                }
            }
        </style>
    """, unsafe_allow_html=True)

    st.markdown(f"""
        <div class="snap-logo-dashboard">
            <img src='{logo_url}' style='height:85px; flex-shrink:0;' />
            <h2 class="snap-logo-dashboard-title">SNAP<br/>CLASS</h2>
        </div>
                """, unsafe_allow_html=True)