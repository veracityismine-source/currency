import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Rupees to World Currency", page_icon="💱")

st.title("💱 Indian Rupees to World Currency Converter")

# API URL (Free Exchange Rate API)
API_URL = "https://open.er-api.com/v6/latest/INR"

@st.cache_data
def get_exchange_rates():
    response = requests.get(API_URL)
    data = response.json()
    return data["rates"]

rates = get_exchange_rates()

amount = st.number_input("Enter Amount in INR", min_value=1.0, value=100.0)

if st.button("Convert to All Currencies"):
    
    converted_data = {}
    
    for currency, rate in rates.items():
        converted_data[currency] = round(amount * rate, 2)

    df = pd.DataFrame.from_dict(converted_data, orient="index", columns=["Converted Amount"])
    df.index.name = "Currency"
    df.reset_index(inplace=True)

    st.success("Conversion Completed ✅")
    st.dataframe(df, use_container_width=True)

    # Download option
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download as CSV",
        data=csv,
        file_name="currency_conversion.csv",
        mime="text/csv"
    )