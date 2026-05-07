import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt


def generate_visualizations(df):

    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    categorical_cols = df.select_dtypes(include='object').columns.tolist()

    # -------------------------------
    # HISTOGRAM
    # -------------------------------

    if numeric_cols:

        st.subheader("📊 Histogram")

        hist_col = st.selectbox(
            "Select Column for Histogram",
            numeric_cols,
            key="hist"
        )

        fig = px.histogram(
            df,
            x=hist_col,
            nbins=30,
            title=f"Distribution of {hist_col}",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -------------------------------
    # SCATTER PLOT
    # -------------------------------

    if len(numeric_cols) >= 2:

        st.subheader("🔵 Scatter Plot")

        x_col = st.selectbox(
            "Select X-axis",
            numeric_cols,
            key="scatter_x"
        )

        y_col = st.selectbox(
            "Select Y-axis",
            numeric_cols,
            key="scatter_y"
        )

        fig2 = px.scatter(
            df,
            x=x_col,
            y=y_col,
            color=y_col,
            title=f"{x_col} vs {y_col}",
            template="plotly_dark"
        )

        st.plotly_chart(fig2, use_container_width=True)

    # -------------------------------
    # BOX PLOT
    # -------------------------------

    if numeric_cols:

        st.subheader("📦 Box Plot")

        box_col = st.selectbox(
            "Select Column for Box Plot",
            numeric_cols,
            key="box"
        )

        fig3 = px.box(
            df,
            y=box_col,
            title=f"Box Plot of {box_col}",
            template="plotly_dark"
        )

        st.plotly_chart(fig3, use_container_width=True)

    # -------------------------------
    # LINE CHART
    # -------------------------------

    if len(numeric_cols) >= 2:

        st.subheader("📈 Line Chart")

        line_x = st.selectbox(
            "Select X-axis for Line Chart",
            df.columns,
            key="line_x"
        )

        line_y = st.selectbox(
            "Select Y-axis for Line Chart",
            numeric_cols,
            key="line_y"
        )

        fig4 = px.line(
            df,
            x=line_x,
            y=line_y,
            title=f"{line_y} Trend",
            template="plotly_dark"
        )

        st.plotly_chart(fig4, use_container_width=True)

    # -------------------------------
    # PIE CHART
    # -------------------------------

    if categorical_cols:

        st.subheader("🥧 Pie Chart")

        pie_col = st.selectbox(
            "Select Category",
            categorical_cols,
            key="pie"
        )

        pie_data = df[pie_col].value_counts().reset_index()

        pie_data.columns = [pie_col, "Count"]

        fig5 = px.pie(
            pie_data,
            names=pie_col,
            values="Count",
            title=f"{pie_col} Distribution",
            template="plotly_dark"
        )

        st.plotly_chart(fig5, use_container_width=True)

    # -------------------------------
    # VIOLIN PLOT
    # -------------------------------

    if numeric_cols:

        st.subheader("🎻 Violin Plot")

        violin_col = st.selectbox(
            "Select Column for Violin Plot",
            numeric_cols,
            key="violin"
        )

        fig6 = px.violin(
            df,
            y=violin_col,
            box=True,
            points="all",
            title=f"Violin Plot of {violin_col}",
            template="plotly_dark"
        )

        st.plotly_chart(fig6, use_container_width=True)

    # -------------------------------
    # CORRELATION HEATMAP
    # -------------------------------

    if len(numeric_cols) > 1:

        st.subheader("🔥 Correlation Heatmap")

        corr = df[numeric_cols].corr()

        fig, ax = plt.subplots(figsize=(10, 6))

        sns.heatmap(
            corr,
            annot=True,
            cmap="coolwarm",
            ax=ax
        )

        st.pyplot(fig)