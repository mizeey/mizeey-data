import streamlit as st

st.set_page_config(page_title="Mizeey App", layout="centered")

st.title("👋 Sannu da zuwa Mizeey App")
st.write("Wannan shi ne Streamlit app dinka na farko a GitHub.")

st.divider()

st.header("Calculator Mai Sauƙi")
num1 = st.number_input("Lamba ta 1", value=0)
num2 = st.number_input("Lamba ta 2", value=0)

if st.button("Ƙara Su"):
    result = num1 + num2
    st.success(f"Sakamakon: {num1} + {num2} = {result}")
