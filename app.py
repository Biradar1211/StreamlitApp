import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Title
st.title("🔢 Number Checker")

# Number input
num = st.number_input("Enter a number:", value=0)

# Button to check if the number is positive/negative/zero
if st.button("Check"):
    if num == 0:
        st.success("🟡 The number is Zero.")
    elif num > 0:
        st.success("🟢 The number is Positive.")
    else:
        st.warning("🔴 The number is Negative.")

# DataFrame and Charts
st.subheader("📊 Data Visualization")
df = pd.DataFrame(np.random.randn(10, 2), columns=['Column 1', 'Column 2'])
st.line_chart(df)
st.bar_chart(df)

# Media layout
st.subheader("🖼️ Media Layout")
st.image(r"C:\Users\BIRADAR\OneDrive\Desktop\AI Training\StreamlitApp\IMG_9023.JPG", caption="Sample Image", use_container_width=True)

st.video(r"C:\Users\BIRADAR\OneDrive\Desktop\AI Training\StreamlitApp\VN20250610_133616.mp4", start_time=0)

# Audio file
audio_path = r"C:\Users\BIRADAR\OneDrive\Desktop\AI Training\StreamlitApp\WhatsApp Audio 2025-06-07 at 18.22.33_04452a03.mp3"
with open(audio_path, "rb") as audio_file:
    st.audio(audio_file.read(), format='audio/mp3')

# File uploading and showing content
st.subheader("📂 File Upload")
upload_file = st.file_uploader("Upload a CSV file", type=["csv"])
if upload_file is not None:
    df_uploaded = pd.read_csv(upload_file)
    st.dataframe(df_uploaded)

# Markdown & Text Inputs
st.title("📝 Text and Markdown Demo")
st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("**Bold**, *Italic*, `Code`, [Link to Streamlit](https://streamlit.io/)")
st.code("for i in range(5):\n    print(i)", language='python')

# Widgets
st.text_input("Enter some text")
st.text_area("Enter more text")
st.number_input("Enter a number", min_value=0, max_value=100, value=50)
st.slider("Select a range", 0, 100, (25, 75))
st.selectbox("Choose a dish", ["Pasta", "Pizza", "Burger", "Salad"])
st.multiselect("Choose Toppings", ["Cheese", "Olives", "Peppers", "Onions"])
st.radio("Select an option", ["Option 1", "Option 2", "Option 3"])
st.checkbox("Check this box")

if st.button("Click Me"):
    st.success("✅ Button clicked!")

if st.checkbox("Show Details"):
    st.info("ℹ️ Here are some details about the app.")

# Conditional display based on radio button
option = st.radio("Choose View", ["Show Data", "Show Chart"])
if option == "Show Data":
    st.write("Here is the data:")
    st.dataframe(df)
else:
    st.write("Here is the chart:")
    st.line_chart(df)

# Login form
st.title("🔐 Login Form")
with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submit_button = st.form_submit_button("Login")
    if submit_button:
        st.success(f"Welcome {username}!")

# Two-column layout
col1, col2 = st.columns(2)
with col1:
    st.button("Press Me in col1")
with col2:
    st.button("Press Me in col2")

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 5, 6])
st.pyplot(fig)

import plotly.express as px
df_plotly = px.data.iris()
fig_plotly = px.scatter(df_plotly, x='sepal_width', y='sepal_length', color='species')
st.plotly_chart(fig_plotly)
