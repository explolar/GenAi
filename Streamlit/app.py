import streamlit as st
import pandas as pd
import numpy as np

## Title of application
st.title("Hello Stramlit")
## run python -m streamlit run app.py

## Display simpler text
st.write("This is my first Streamlit app")

## Display dataframes
df=pd.DataFrame({
    'Column 1': [1,2,3,4],  
    'Column 2': [10,20,30,40]
})
# Displaying dataframe using st.dataframe
st.write("Here is a simple dataframe:")
st.dataframe(df)
# Create a line chart
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)
st.line_chart(chart_data)
