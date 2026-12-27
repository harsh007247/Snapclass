import streamlit as st
def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div class="snap-subject-card">
            <h3 class="snap-subject-title">{name}</h3>
            <p class="snap-subject-meta">Code : <span class="snap-subject-code">{code}</span> | Section : {section}</p>
        """

    if stats:
        html += '<div class="snap-subject-stats">'
        for icon, label, value in stats:
            html += f'<div class="snap-subject-stat">{icon} <b>{value}</b> {label}</div>'
        html += "</div>"

    html += "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()