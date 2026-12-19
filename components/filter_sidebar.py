import streamlit as st


def _field_row(label: str, key: str) -> str:
    badge, field = st.columns([1.1, 4], gap="small", vertical_alignment="center")

    with badge:
        st.markdown('<div class="rp-badge">Rp</div>', unsafe_allow_html=True)

    with field:
        return st.text_input(
            label,
            placeholder=label,
            label_visibility="collapsed",
            key=key,
        )


def filter_sidebar() -> dict:
    st.markdown('<div class="filter-title">Filter</div>', unsafe_allow_html=True)

    with st.container(key="filter_card"):
        st.markdown('<div class="filter-section">Harga</div>', unsafe_allow_html=True)
        min_price = _field_row("Harga Minimum", "filter_min_price")
        max_price = _field_row("Harga Maksimum", "filter_max_price")

        st.markdown('<div class="filter-section">Rating</div>', unsafe_allow_html=True)
        rating_4_up = st.checkbox("Rating 4 ke atas", key="filter_rating_4")

    return {
        "min_price": min_price.strip(),
        "max_price": max_price.strip(),
        "rating_4_up": rating_4_up,
    }