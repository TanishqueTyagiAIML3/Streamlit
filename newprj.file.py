import streamlit as st
import pandas as pd
st.title("Data Anlysis")
df=pd.read_csv('midterm_student_performance_dataset.csv')
st.subheader(f"Total Rows and Columns {df.shape}")
st.subheader("Data given")
st.dataframe(df)
st.subheader("Scatter Chart")
st.scatter_chart(df,x='Study_Hours_Per_Week',y='Aptitude_Score')
st.subheader("Perform Calculation")
null=df.isnull().sum()
option=st.selectbox("Select option",['Null Value','Top five colum','Describe']
)
result=pd.DataFrame({})
if st.button("Show me"):
    if option=="Top five colum":
        result=df.head(5)
    elif option=="Describe":
        result=df.describe()
    else:
        result=df.isnull().sum()
if result is not None:
    st.dataframe(result)