import streamlit as st
import pandas as pd
import numpy as np

st.title("Streamlit Text Input")
name=st.text_input("Enter your name:", "Type here...")

## Creating slider widget
age=st.slider("Select your age:",0,100,25)

optionas=["python","java","c++","javascript"]
choice=st.selectbox("Select your favorite programming language:",optionas)


if name:
    st.write(f"Hello, {name}!,you are {age} years old.")
    st.write(f"Your favorite programming language is {choice}.")

df=pd.DataFrame({
    'Column 1': [1,2,3,4],  
    'Column 2': [10,20,30,40]
})
df.to_csv("sample_data.csv",index=False)
st.write(df)

#Upload file
uploaded_file=st.file_uploader("Choose a CSV file",type="csv")
if uploaded_file is not None:
    data=pd.read_csv(uploaded_file)
    st.write(data)
