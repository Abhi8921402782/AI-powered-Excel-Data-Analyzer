import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("📊 AI-Powered Excel Data Analyzer")

# Upload Excel File
uploaded_file = st.file_uploader("Upload your Excel file", type=["xlsx", "xls"])

if uploaded_file:
    # Read file
    df = pd.read_excel(uploaded_file)

    st.subheader("📂 Raw Data Preview")
    st.dataframe(df.head())

    # --- Data Cleaning ---
    st.subheader("🧹 Data Cleaning")
    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Fill missing numeric values with mean
    for col in df.select_dtypes(include=['float64', 'int64']).columns:
        df[col].fillna(df[col].mean(), inplace=True)

    # Fill missing categorical values with mode
    for col in df.select_dtypes(include=['object']).columns:
        df[col].fillna(df[col].mode()[0], inplace=True)

    st.success("Data cleaned: null values handled & duplicates removed ✅")
    st.dataframe(df.head())

    # --- Data Summary ---
    st.subheader("📈 Data Summary")
    st.write(df.describe())

    # --- Chart Generator ---
    st.subheader("📊 Auto Charts")
    chart_type = st.selectbox("Choose Chart Type", ["Bar Chart", "Line Chart", "Pie Chart", "Scatter Plot"])

    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
    if len(numeric_cols) >= 1:
        x_axis = st.selectbox("X-axis", df.columns)
        y_axis = st.selectbox("Y-axis", numeric_cols)

        if st.button("Generate Chart"):
            fig, ax = plt.subplots()

            if chart_type == "Bar Chart":
                df.groupby(x_axis)[y_axis].sum().plot(kind="bar", ax=ax)
            elif chart_type == "Line Chart":
                df.groupby(x_axis)[y_axis].sum().plot(kind="line", ax=ax)
            elif chart_type == "Pie Chart":
                df.groupby(x_axis)[y_axis].sum().plot(kind="pie", ax=ax, autopct='%1.1f%%')
            elif chart_type == "Scatter Plot":
                ax.scatter(df[x_axis], df[y_axis])

            st.pyplot(fig)

