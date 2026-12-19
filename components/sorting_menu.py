import streamlit as st

SORT_OPTIONS = [
    "Harga Tertinggi",
    "Harga Terendah",
    "Rating Tertinggi",
    "Terpopuler",
]


def sorting_menu() -> str:
    with st.container(key="sort_row"):
        _, label_col, select_col = st.columns(
            [5, 1.2, 2.6], gap="small", vertical_alignment="center"
        )

        with label_col:
            st.markdown('<div class="sort-label">Urutkan:</div>', unsafe_allow_html=True)

        with select_col:
            return st.selectbox(
                "Urutkan",
                SORT_OPTIONS,
                label_visibility="collapsed",
                key="sort_option",
            )