"""
Mini Data Explorer - Streamlit Project

Run:
    streamlit run app.py
"""

import streamlit as st
import pandas as pd
import numpy as np


# ---------- 1. Page setup ----------

st.set_page_config(
    page_title="Mini Data Explorer",
    page_icon="📊",
    layout="wide"
)


# ---------- 2. Memory (session_state) ----------

if "last_file_name" not in st.session_state:
    st.session_state.last_file_name = ""


# ---------- 3. Sidebar ----------

with st.sidebar:

    st.header("📊 About")

    st.write("Mini Data Explorer")

    st.write(
        "Upload a CSV file and explore your dataset "
        "using statistics and charts."
    )

    st.divider()

    st.write("Built with:")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Pandas")
    st.write("- NumPy")


# ---------- 4. Title ----------

st.title("📊 Mini Data Explorer")

st.caption(
    "Upload your CSV file, analyze data, "
    "filter values and visualize results."
)


# ---------- 5. Inputs ----------

uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)


# ---------- 6. Action + logic ----------

if uploaded_file is not None:

    try:

        df = pd.read_csv(uploaded_file)

        st.session_state.last_file_name = uploaded_file.name

        st.success(
            f"Successfully uploaded: {uploaded_file.name}"
        )

        numeric_columns = df.select_dtypes(
            include=np.number
        ).columns.tolist()

    except Exception as e:

        st.error(f"Error reading CSV file: {e}")

        st.stop()


# ---------- 7. Output ----------

if uploaded_file is not None:

    st.subheader("📋 Dataset Preview")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.divider()

    st.subheader("📌 Dataset Information")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Rows",
            df.shape[0]
        )

    with col2:

        st.metric(
            "Total Columns",
            df.shape[1]
        )

    with col3:

        st.metric(
            "Missing Values",
            int(df.isnull().sum().sum())
        )

    st.divider()

    st.subheader("📈 Statistical Summary")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )

    st.divider()

    st.subheader("🔍 Missing Values Analysis")

    st.dataframe(
        df.isnull().sum().rename("Missing Count")
    )

    st.divider()

    st.subheader("🎯 Data Filtering")

    if numeric_columns:

        selected_column = st.selectbox(
            "Select a numerical column",
            numeric_columns
        )

        min_value = float(df[selected_column].min())

        max_value = float(df[selected_column].max())

        if pd.isna(min_value) or pd.isna(max_value):

            st.warning(
                "Selected column has no valid values."
            )

            filtered_df = df.copy()

        elif min_value < max_value:

            selected_range = st.slider(
                "Choose value range",
                min_value=min_value,
                max_value=max_value,
                value=(min_value, max_value)
            )

            filtered_df = df[
                (df[selected_column] >= selected_range[0]) &
                (df[selected_column] <= selected_range[1])
            ]

        else:

            filtered_df = df.copy()

        st.write("Filtered Dataset")

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

        st.write(
            f"Filtered Rows: {len(filtered_df)}"
        )

        st.divider()

        st.subheader("📊 Data Visualization")

        chart_column = st.selectbox(
            "Select column for chart",
            numeric_columns
        )

        chart_type = st.selectbox(
            "Select chart type",
            ["Bar Chart", "Line Chart"]
        )

        chart_data = filtered_df[
            [chart_column]
        ].dropna()

        if not chart_data.empty:

            if chart_type == "Bar Chart":

                st.bar_chart(chart_data)

            else:

                st.line_chart(chart_data)

        else:

            st.warning(
                "No data available for this chart."
            )

        st.divider()

        st.subheader("📥 Download Data")

        csv_data = filtered_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Filtered CSV",
            data=csv_data,
            file_name="filtered_data.csv",
            mime="text/csv"
        )

    else:

        st.warning(
            "No numerical columns found in this CSV file."
        )

        csv_data = df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download CSV",
            data=csv_data,
            file_name="dataset.csv",
            mime="text/csv"
        )

else:

    st.info(
        "👆 Upload a CSV file to start exploring your data."
    )