import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.analysis import dataset_summary
from utils.visualization import generate_visualizations
from utils.insights import generate_ai_insights
from utils.recommendations import generate_recommendations
from utils.ml_analysis import detect_outliers
from utils.chatbot import chat_with_data



st.set_page_config(
    page_title="AI Data Storytelling",
    layout="wide"
)


st.title("📊 AI-Powered Data Storytelling Assistant")



uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)



if uploaded_file:

    
    df = load_data(uploaded_file)

    
    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Shape")
    st.write(df.shape)

    st.subheader("Dataset Columns")
    st.write(df.columns.tolist())

    summary = dataset_summary(df)

    st.subheader("📊 Summary Statistics")
    st.write(summary)

    st.subheader("Visualizations")
    generate_visualizations(df)

    st.subheader("Outlier Detection")

    outliers = detect_outliers(df)

    if outliers is not None and not outliers.empty:

        st.write("Detected abnormal records in dataset:")

        st.dataframe(outliers.head())

    else:

        st.warning("No outliers detected.")

    st.subheader("💬 Chat With Your Dataset")

    user_question = st.text_input(
        "Ask any question about your data"
    )

    if user_question:

        with st.spinner("Thinking..."):

            answer = chat_with_data(df, user_question)

        st.success(answer)

    st.subheader("AI Insights")

    insights = generate_ai_insights(df, summary)

    st.write(insights)

    st.subheader("💡 Business Recommendations")

    recs = generate_recommendations(df)

    st.write(recs)