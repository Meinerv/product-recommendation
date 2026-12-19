import streamlit as st


def search_bar(key: str, value: str = "") -> str:
    query = st.text_input(
        "Search product",
        value=value,
        placeholder="Cari kebutuhan disini",
        label_visibility="collapsed",
        key=key,
    )
    return query.strip()


def mode_toggle(key: str = "mode_toggle") -> str:
    current = st.session_state.get("mode", "Basic")

    choice = st.segmented_control(
        "Algorithm Mode",
        ["Smart", "Basic"],
        default=current,
        key=key,
        label_visibility="collapsed",
    )

    st.session_state.mode = choice or current
    return st.session_state.mode