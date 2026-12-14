import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <style>
            .subject-card {{
                position: relative;
                cursor: default;
                transform: translateY(0) scale(1);
                transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
                will-change: transform;
            }}

            .subject-card:hover {{
                transform: translateY(-6px) scale(1.01) !important;
                border-color: #5865F2 !important;
                box-shadow: 0 16px 32px rgba(88, 101, 242, 0.18) !important;
            }}
        </style>
        <div class="subject-card" style="box-sizing:border-box; height:220px; background:white; border-left:8px solid #EB459E; padding:25px; border-radius:20px; border:1px solid #d8dcf0; box-shadow:0 8px 22px rgba(88,101,242,0.08); margin-bottom:12px; overflow:hidden; transition:transform 0.25s ease, box-shadow 0.25s ease;">
        <h3 style="margin:0; color:#1e293b; font-size:1.5rem;">{name}</h3>
        <p style="color:#64748b; margin:10px 0 16px;">Code: <span style="background:#E0E3FF; color:#5865F2; padding:2px 8px; border-radius:5px;">{code}</span> &nbsp;|&nbsp; Section: {section}</p>
        """

    if stats:
        html += """
        <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
        """
        for icon, label, value in stats:
            html += f'<div style="background:#EB459E10; padding:7px 12px; border-radius:12px; font-size:0.9rem;">{icon} <b>{value}</b> {label}</div>'
        html += "</div>"

    html += "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()