import pandas as pd
import streamlit as st
from data_loader import load_pk_catalog
from theme import apply_theme

apply_theme("Shop | FitCheck AI")

st.title("Shop")
st.caption("Pakistan-only catalog filters. Starter prices are marked until verified per SKU.")

catalog = load_pk_catalog()
if not catalog:
    st.warning("Catalog is empty. Add items to data/pk_catalog.json.")
    st.stop()

col1, col2, col3, col4 = st.columns(4)
brands = sorted({item["brand"] for item in catalog})
genders = sorted({item["gender"] for item in catalog})
traditions = sorted({item["tradition"] for item in catalog})
max_price = max(item["price_pkr"] for item in catalog)

with col1:
    selected_brands = st.multiselect("Brand", brands, default=brands)
with col2:
    selected_genders = st.multiselect("Gender", genders, default=genders)
with col3:
    selected_traditions = st.multiselect("Style", traditions, default=traditions)
with col4:
    budget_cap = st.slider("Max budget (PKR)", min_value=1000, max_value=max(max_price, 10000), value=max(max_price, 7000), step=500)

filtered = [
    item
    for item in catalog
    if item["brand"] in selected_brands
    and item["gender"] in selected_genders
    and item["tradition"] in selected_traditions
    and item["price_pkr"] <= budget_cap
]

st.write(f"Showing **{len(filtered)}** items")

if filtered:
    df = pd.DataFrame(filtered)[
        ["brand", "title", "gender", "tradition", "category", "color", "price_pkr", "last_updated", "is_placeholder_price"]
    ]
    st.dataframe(df, use_container_width=True, hide_index=True)

    for item in filtered:
        with st.container(border=True):
            c_left, c_right = st.columns([3, 1])
            with c_left:
                st.markdown(f"**{item['brand']}** — {item['title']}")
                st.caption(f"{item['gender']} · {item['tradition']} · {item['category']} · {item['color']} · Updated {item['last_updated']}")
            with c_right:
                st.markdown(f"**PKR {item['price_pkr']:,}**")
                if item["product_url"]:
                    st.link_button("Open store", item["product_url"])
else:
    st.info("No items match those filters. Raise the PKR budget slider.")
