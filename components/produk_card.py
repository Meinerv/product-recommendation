import streamlit as st


def produk_card(product: dict | None = None) -> None:
    info = ""

    if product:
        info = (
            '<div class="product-info">'
            f'<div class="product-name">{product.get("name", "")}</div>'
            f'<div class="product-price">Rp {product.get("price", 0):,}</div>'
            f'<div class="product-rating">★ {product.get("rating", 0)}</div>'
            "</div>"
        )

    st.markdown(
        f'<div class="product-card"><div class="product-image"></div>{info}</div>',
        unsafe_allow_html=True,
    )


def produk_grid(products: list | None = None, count: int = 8, per_row: int = 4) -> None:
    items = products if products else [None] * count

    for start in range(0, len(items), per_row):
        columns = st.columns(per_row, gap="small")

        for column, product in zip(columns, items[start:start + per_row]):
            with column:
                produk_card(product)