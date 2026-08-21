import streamlit as st
import pandas as pd
import numpy as nd 
import matplotlib.pyplot as plt 
import requests


st.title("Hello,streamlit")
st.write("This is your 1st streamlit :streamlit:")
st.text("lets get started")
name=st.text_input("Enter Your Name:")
if st.button("Greets!"):
    st.success(f"Hello {name}!*Sir")
df=pd.DataFrame(nd.random.randn(10,2),columns=['A','B'])  
st.line_chart(df)  
st.bar_chart(df)
st.video("https://youtu.be/IuUzwAAkKHs?si=455wc9x1j1x3ZvMv")
st.image("https://cdnb.artstation.com/p/marketplace/presentation_assets/003/430/265/large/file.jpg?1706950304")
upload_file=st.file_uploader("upload the csv.",type="csv")
if upload_file:
    df=pd.read_csv(upload_file)
    st.dataframe(df)
st.sidebar.title("Navigator")
st.sidebar.subheader("about")
st.number_input("Enter your marks",min_value=0,max_value=100)
st.slider("Choose your rating",0,10)
st.text_area("enter 300 word essay:")
st.markdown("I am **bold**,i am *ittalic*,i am 'code',i am link [YCCE]( https://ycce.edu/)")
st.code("for i in range(5):print(i)",language="python")
st.selectbox("select your grade",['A','B','C'])
st.multiselect("select your grade",["samosa","sweet","juice","chutti"])
st.checkbox("agree to t&p")
option=st.radio("select your choice",["aa","bb","cc"],index=0)
if option =="aa":
    st.write("1 day holiday alloted")
if option =="bb": 
    st.write("2 day holiday alloted")
if option=="cc":
    st.write("fail")

    import matplotlib.pyplot as plt
    fig,ax = plt.subplots()
    ax.plot([1,2,3],[1,4,9])
    st.pyplot(fig)

    df = px.data.iris()
    fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")
    st.plotly_chart(fig)

    question = st.text_input("Ask Me Anything")

if st.button("Ask AI"):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma2:2b",
            "prompt": question,
            "stream": False,
            "temperature": 0.7
            # "messages":[{"role": "user", "content": question}]
        }
    )

    answer = response.json()["response"]

    st.write(answer)


