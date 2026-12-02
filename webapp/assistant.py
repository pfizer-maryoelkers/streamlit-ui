"""Optional link to the Microsoft Copilot assistant.

The address is read from the app's Streamlit secrets (COPILOT_AGENT_URL) so the
internal link is never stored in this public repo. No secret set = no button.
"""
import streamlit as st


def _agent_url() -> str:
    try:
        url = str(st.secrets.get("COPILOT_AGENT_URL", "")).strip()
    except Exception:  # no secrets configured
        return ""
    return url if url.startswith("https://") else ""


def render_assistant_button() -> None:
    url = _agent_url()
    if not url:
        return
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        st.link_button("Ask the Financial Automation assistant", url,
                       icon=":material/chat:", use_container_width=True,
                       help="Opens Microsoft Copilot in a new tab. Pfizer sign-in required.")
