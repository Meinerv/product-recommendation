import streamlit as st
from pathlib import Path

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Product Recommendation",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# LOAD CSS
# ==========================================

CSS_PATH = Path(__file__).parent / "assets" / "styles" / "style.css"

with open(CSS_PATH, "r", encoding="utf-8") as file:
    st.markdown(
        f"<style>{file.read()}</style>",
        unsafe_allow_html=True
    )

# ==========================================
# SESSION STATE
# ==========================================

if "mode" not in st.session_state:
    st.session_state.mode = "Basic"

if "selected_category" not in st.session_state:
    st.session_state.selected_category = None

if "search_query" not in st.session_state:
    st.session_state.search_query = ""

if "submitted_query" not in st.session_state:
    st.session_state.submitted_query = ""

# ==========================================
# HEADER
# ==========================================

with st.container(key="header_row"):

    header_left, header_space, header_right = st.columns(
        [4, 2, 1.5],
        vertical_alignment="center"
    )

    with header_left:
        st.markdown(
            """
            <div class="header-title">
                Product Recommendation.
            </div>
            <div class="header-subtitle">
                Find the right product for you.
            </div>
            """,
            unsafe_allow_html=True
        )

    with header_right:
        st.session_state.mode = st.selectbox(
            "Algorithm Mode",
            ["Basic", "Smart"],
            index=["Basic", "Smart"].index(st.session_state.mode),
            label_visibility="collapsed"
        )

# ==========================================
# HERO SECTION
# ==========================================

st.markdown(
    """
    <div class="hero-section">
        <div class="hero-title">
            Find Your Perfect Product.
        </div>
        <div class="hero-description">
            Discover products based on price, rating,
            and popularity with smart sorting.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# KONTEN TENGAH
# Search bar & kategori berada dalam satu kolom tengah
# supaya tepi kiri-kanannya sejajar.
# ==========================================

_, main_col, _ = st.columns([0.5, 9, 0.5])

with main_col:

    # ------------------------------------------
    # SEARCH BAR
    # ------------------------------------------

    search_input, search_button = st.columns(
        [6, 1],
        gap="small",
        vertical_alignment="center"
    )

    with search_input:
        search_query = st.text_input(
            "Search product",
            placeholder="Search for products...",
            label_visibility="collapsed",
            key="search_query"
        )

    with search_button:
        # key="search_btn" -> class CSS: .st-key-search_btn
        search_clicked = st.button(
            "Search",
            key="search_btn",
            use_container_width=True
        )

    if search_clicked:
        st.session_state.submitted_query = search_query.strip()

        if st.session_state.submitted_query:
            st.switch_page("pages/results.py")
        else:
            st.warning("Please enter a product name.")

    # ------------------------------------------
    # CATEGORY MENU
    # ------------------------------------------

    st.markdown(
        """
        <div class="category-heading">
            EXPLORE BY CATEGORY
        </div>
        """,
        unsafe_allow_html=True
    )

    categories = [
        "Makanan & Minuman",
        "Olahraga",
        "Pertukangan",
        "Kesehatan",
        "Handphone & Tablet",
        "Elektronik"
    ]

    category_columns = st.columns(6, gap="small")

    for index, category in enumerate(categories):

        with category_columns[index]:

            if st.button(
                category,
                key=f"category_{index}",
                use_container_width=True
            ):
                st.session_state.selected_category = category
                st.switch_page("pages/results.py")

# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div class="footer-text">
        Product Recommendation System
    </div>
    """,
    unsafe_allow_html=True
)
