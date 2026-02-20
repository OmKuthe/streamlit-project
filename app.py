import streamlit as st
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 

#display the text content
st.title("Streamlit app")
st.write("Hello Om!!")
st.text("Lets start")

# Creating Charts using pandas and numpy
df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)

#Sidebar image and video

st.sidebar.title("Sidebar and Image and video")
st.title("Sir's Favourite Four")
st.image(
    "img.jpeg"
)
st.title("Rock & Roll   ")
st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

upload_file=st.file_uploader("Upload a CSV file",type='csv')

if upload_file:
    df=pd.read_csv(upload_file)
    st.dataframe(df)

#taking user input;

name=st.text_input("Enter Name:")
if st.button("Submit"):
    st.success(f"Hello,{name}!!")

st.header("Header")
st.subheader("Subheader")
st.markdown("**BOLD**,*Italic*,*'Code,[Link](https://streamlit.io)")
st.code("for i in range (5): print(i)",language="python")

st.text_input("What is your name?")
st.text_area("Write something")
st.number_input("Pick a number",min_value=0,max_value=100)
st.slider("Choose a range",0,100)
st.selectbox    ("Sekect a fruit",["Apple","Banana","Mango"])
st.radio("pick one",["Option A","Option B"])
st.checkbox("I agree the terms and conditions")

fig,ax = plt.subplots()
ax.plot([1,2,3],[1,4,9])

st.pyplot(fig)