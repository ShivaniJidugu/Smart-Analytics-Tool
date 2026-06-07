import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Smart Analytics Tool")

uploaded_file = st.file_uploader("Upload a CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Missing Values Analysis")
    st.write(df.isnull().sum())

    st.subheader("Statistical Summary")
    st.write(df.describe())

    numeric_columns = df.select_dtypes(include="number").columns

    if len(numeric_columns) > 0:

        st.subheader("Histogram")
        hist_col = st.selectbox("Select Column", numeric_columns)
        fig = px.histogram(df, x=hist_col)
        st.plotly_chart(fig)

        st.subheader("Scatter Plot")
        x_col = st.selectbox("Select X Axis", numeric_columns)
        y_col = st.selectbox("Select Y Axis", numeric_columns)
        fig2 = px.scatter(df, x=x_col, y=y_col)
        st.plotly_chart(fig2)

        st.subheader("Box Plot")
        box_col = st.selectbox("Select Box Plot Column", numeric_columns)
        fig3 = px.box(df, y=box_col)
        st.plotly_chart(fig3)