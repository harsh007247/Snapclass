import streamlit as st


def footer_home():
    # logo_url = "https://raw.githubusercontent.com/harsh007247/sticker_of_harsh/main/Glossy%20Black%20Harsh%20Calligraphy%20Logo.png"
    
    st.markdown("""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
        <p style="font-weight:bold; color:var(--snap-home-footer-color, #FFFFFF);"> Created with ❤️ by HARSH </p>  
        </div>
                
                """, unsafe_allow_html=True)


def footer_dashboard():
    # logo_url = "https://raw.githubusercontent.com/harsh007247/sticker_of_harsh/main/Glossy%20Black%20Harsh%20Calligraphy%20Logo.png"
    
    st.markdown("""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
        <p style="font-weight:bold; color:inherit;"> Created with ❤️ by HARSH </p>  
        </div>
                
                """, unsafe_allow_html=True)