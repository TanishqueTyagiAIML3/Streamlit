import streamlit as st
import pandas as pd
st.title("Data Anlysis")
df=pd.read_csv('midterm_student_performance_dataset.csv')
st.subheader("Data given")
st.dataframe(df)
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