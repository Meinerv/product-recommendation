import streamlit as st
from pathlib import Path

from components.search_bar import search_bar, mode_toggle
from components.filter_sidebar import filter_sidebar
from components.sorting_menu import sorting_menu
from components.produk_card import produk_grid

st.set_page_config(
    page_title="Product Recommendation",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

CSS_PATH = Path(__file__).parent.parent / "assets" / "styles" / "style.css"

with open(CSS_PATH, "r", encoding="utf-8") as file:
    st.markdown(f"<style>{file.read()}</style>", unsafe_allow_html=True)

st.session_state.setdefault("mode", "Basic")
st.session_state.setdefault("selected_category", None)
st.session_state.setdefault("submitted_query", "")

# ---------- TOP BAR ----------
back_col, search_col, toggle_col, _ = st.columns(
    [2, 6, 1.6, 2],
    vertical_alignment="center"
)

with back_col:
    st.page_link("app.py", label="← Beranda")   # hapus baris ini kalau tidak perlu

with search_col:
    query = search_bar("results_search", st.session_state.submitted_query)
    st.session_state.submitted_query = query

with toggle_col:
    mode = mode_toggle()

st.markdown('<div class="topbar-divider"></div>', unsafe_allow_html=True)

# ---------- FILTER (kiri) + PRODUK (kanan) ----------
filter_col, product_col = st.columns([1, 4], gap="large")

with filter_col:
    filters = filter_sidebar()

with product_col:
    sort_by = sorting_menu()
    produk_grid(count=8)    # 8 kartu placeholder, gambar kosong