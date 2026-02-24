import streamlit as st
import pandas as pd
import os

FILE = "mindscape_centers.csv"


st.set_page_config(
    page_title="MindScape Stream Dashboard",
    layout="wide"
)

st.markdown(
    "<h1 style='color:#6A1B9A;'>🧠 MindScape Stream Dashboard</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='color:gray;'>CSV based Mental Wellness Management System</p>",
    unsafe_allow_html=True
)


def load_data():
    if not os.path.exists(FILE):
        df = pd.DataFrame(columns=[
            "center_id","center_name","state",
            "city","region","care_type","contact"
        ])
        df.to_csv(FILE, index=False)
    return pd.read_csv(FILE)


def save_data(df):
    df.to_csv(FILE, index=False)


menu = st.sidebar.radio(
    "📌 Menu",
    ["View Centers", "Add Center", "Update Center", "Delete Center"]
)


if st.sidebar.button("🔄 Refresh Data"):
    st.cache_data.clear()
    st.rerun()


if menu == "View Centers":
    st.subheader("📋 Wellness Centers Table")

    df = load_data()
    st.dataframe(df, use_container_width=True)


elif menu == "Add Center":
    st.subheader("➕ Add New Center")

    df = load_data()
    new_id = int(df["center_id"].max()) + 1 if not df.empty else 1

    name = st.text_input("Center Name")
    state = st.text_input("State")
    city = st.text_input("City")
    region = st.selectbox("Region", ["North","South","East","West"])
    care = st.text_input("Care Type")
    contact = st.text_input("Contact Number")

    if st.button("Add Center"):
        new_row = {
            "center_id": new_id,
            "center_name": name,
            "state": state,
            "city": city,
            "region": region,
            "care_type": care,
            "contact": contact
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        save_data(df)
        st.success("✅ Center Added — Click Refresh")


elif menu == "Update Center":
    st.subheader("✏ Update Center")

    df = load_data()
    cid = st.number_input("Center ID", step=1)
    new_care = st.text_input("New Care Type")
    new_contact = st.text_input("New Contact")

    if st.button("Update Center"):
        df.loc[df["center_id"] == cid, "care_type"] = new_care
        df.loc[df["center_id"] == cid, "contact"] = new_contact
        save_data(df)
        st.success("🔄 Updated — Click Refresh")


elif menu == "Delete Center":
    st.subheader("🗑 Delete Center")

    df = load_data()
    cid = st.number_input("Center ID to Delete", step=1)

    if st.button("Delete Center"):
        df = df[df["center_id"] != cid]
        save_data(df)
        st.warning("❌ Deleted — Click Refresh")