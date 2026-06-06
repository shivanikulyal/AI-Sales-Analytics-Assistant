
import os
import pandas as pd
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-3.5-flash")

st.set_page_config(page_title="AI Sales Analytics Assistant", layout="wide")

st.title("AI Sales Analytics Assistant")
st.write("Upload sales data to view KPIs, charts, and AI-powered business insights.")

uploaded_file = st.file_uploader("Upload Sales File", type=["csv", "xlsx", "xls"])


def load_data(file):
    if file.name.endswith(".csv"):
        try:
            return pd.read_csv(file)
        except UnicodeDecodeError:
            return pd.read_csv(file, encoding="latin1")
    return pd.read_excel(file)


@st.cache_data
def generate_ai_insights(prompt):
    response = model.generate_content(prompt)
    return response.text


# if uploaded_file is not None:
#     df = load_data(uploaded_file)
#     st.sidebar.header("Dashboard Filters")

#     selected_region = st.sidebar.multiselect(
#     "Select Region",
#     df["Region"].unique(),
#     default=df["Region"].unique()
#     )

#     selected_category = st.sidebar.multiselect(
#     "Select Category",
#     df["Category"].unique(),
#     default=df["Category"].unique()
#     )

#     filtered_df = df[
#     (df["Region"].isin(selected_region)) &
#     (df["Category"].isin(selected_category))
#     ]
    

#     st.success("File uploaded successfully")

#     st.subheader("Data Preview")
#     st.dataframe(df.head())

#     order_col = "Order ID" if "Order ID" in df.columns else "Order_ID"
#     product_col = "Product Name" if "Product Name" in df.columns else "Product_Name"

#     total_sales = filtered_df["Sales"].sum()
#     total_profit = filtered_df["Profit"].sum()
#     total_orders = filtered_df[order_col].nunique()
#     avg_order_value = total_sales / total_orders

#     top_category = filtered_df.groupby("Category")["Profit"].sum().idxmax()
#     top_region = filtered_df.groupby("Region")["Sales"].sum().idxmax()
#     top_product = filtered_df.groupby(product_col)["Profit"].sum().idxmax()

#     st.subheader("Key Performance Indicators")

#     col1, col2, col3, col4 = st.columns(4)

#     col1.metric("Total Sales", f"{total_sales:,.2f}")
#     col2.metric("Total Profit", f"{total_profit:,.2f}")
#     col3.metric("Total Orders", total_orders)
#     col4.metric("Average Order Value", f"{avg_order_value:,.2f}")

#     st.divider()

#     st.subheader("Business Visualizations")

#     chart1, chart2 = st.columns(2)

#     with chart1:
#         st.write("Sales by Region")
#         region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
#         st.bar_chart(region_sales)

#     with chart2:
#         st.write("Profit by Category")
#         category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)
#         st.bar_chart(category_profit)

#     chart3, chart4 = st.columns(2)

#     with chart3:
#         st.write("Top 10 Profitable Products")
#         top_products = (
#             df.groupby(product_col)["Profit"]
#             .sum()
#             .sort_values(ascending=False)
#             .head(10)
#         )
#         st.bar_chart(top_products)

#     with chart4:
#         st.write("Sales by Segment")
#         segment_sales = df.groupby("Segment")["Sales"].sum().sort_values(ascending=False)
#         st.bar_chart(segment_sales)

#     st.divider()

#     st.subheader("AI Business Insights")

#     summary = f"""
#     Total Sales: {total_sales:,.2f}
#     Total Profit: {total_profit:,.2f}
#     Total Orders: {total_orders}
#     Average Order Value: {avg_order_value:,.2f}
#     Top Profit Category: {top_category}
#     Top Sales Region: {top_region}
#     Top Profitable Product: {top_product}
#     """

#     prompt = f"""
#     You are a senior business analyst.

#     Analyze the following sales summary and provide:
#     1. Key business insights
#     2. Business risks
#     3. Recommendations to improve sales and profitability

#     Sales Summary:
#     {summary}
#     """

#     if st.button("Generate AI Insights"):
#         try:
#             with st.spinner("Generating AI insights..."):
#                 insights = generate_ai_insights(prompt)

#             st.success("AI Insights Generated")
#             st.write(insights)

#         except Exception:
#             st.warning("Gemini quota reached. Showing fallback business insights.")

#             st.markdown(f"""
# ### Key Insights
# - Total Sales: **{total_sales:,.2f}**
# - Total Profit: **{total_profit:,.2f}**
# - Average Order Value: **{avg_order_value:,.2f}**
# - Top Profit Category: **{top_category}**
# - Top Sales Region: **{top_region}**
# - Top Profitable Product: **{top_product}**

# ### Risks
# - High discounts may reduce profitability.
# - Low-performing categories may impact overall margins.
# - Dependence on one top region or category can increase business risk.

# ### Recommendations
# - Focus marketing and inventory planning on the **{top_category}** category.
# - Strengthen sales strategy in the **{top_region}** region.
# - Review discounting strategy to protect profit margins.
# - Promote high-profit products like **{top_product}**.
# """)
# else:
#     st.info("Please upload a sales CSV or Excel file to begin.")

if uploaded_file is not None:
    df = load_data(uploaded_file)

    st.success("File uploaded successfully")

    # Column handling
    order_col = "Order ID" if "Order ID" in df.columns else "Order_ID"
    product_col = "Product Name" if "Product Name" in df.columns else "Product_Name"
    customer_col = "Customer Name" if "Customer Name" in df.columns else "Customer_Name"

    # Sidebar Filters
    st.sidebar.header("Dashboard Filters")

    selected_region = st.sidebar.multiselect(
        "Select Region",
        options=df["Region"].unique(),
        default=df["Region"].unique()
    )

    selected_category = st.sidebar.multiselect(
        "Select Category",
        options=df["Category"].unique(),
        default=df["Category"].unique()
    )

    filtered_df = df[
        (df["Region"].isin(selected_region)) &
        (df["Category"].isin(selected_category))
    ]

    if filtered_df.empty:
        st.warning("No data available for selected filters.")
        st.stop()

    st.subheader("Data Preview")
    st.dataframe(filtered_df.head())

    # KPI Calculations
    total_sales = filtered_df["Sales"].sum()
    total_profit = filtered_df["Profit"].sum()
    total_orders = filtered_df[order_col].nunique()
    avg_order_value = total_sales / total_orders if total_orders != 0 else 0

    top_category = filtered_df.groupby("Category")["Profit"].sum().idxmax()
    top_region = filtered_df.groupby("Region")["Sales"].sum().idxmax()
    top_product = filtered_df.groupby(product_col)["Profit"].sum().idxmax()

    st.subheader("Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", f"{total_sales:,.2f}")
    col2.metric("Total Profit", f"{total_profit:,.2f}")
    col3.metric("Total Orders", total_orders)
    col4.metric("Average Order Value", f"{avg_order_value:,.2f}")

    st.divider()

    st.subheader("Business Visualizations")

    # Monthly Sales Trend
    st.write("Monthly Sales Trend")

    if "Month" in filtered_df.columns:
        monthly_sales = filtered_df.groupby("Month")["Sales"].sum()
        st.line_chart(monthly_sales)
    elif "Order_Date" in filtered_df.columns:
        filtered_df["Order_Date"] = pd.to_datetime(filtered_df["Order_Date"], errors="coerce")
        monthly_sales = filtered_df.groupby(filtered_df["Order_Date"].dt.to_period("M").astype(str))["Sales"].sum()
        st.line_chart(monthly_sales)
    elif "Order Date" in filtered_df.columns:
        filtered_df["Order Date"] = pd.to_datetime(filtered_df["Order Date"], errors="coerce")
        monthly_sales = filtered_df.groupby(filtered_df["Order Date"].dt.to_period("M").astype(str))["Sales"].sum()
        st.line_chart(monthly_sales)

    chart1, chart2 = st.columns(2)

    with chart1:
        st.write("Sales by Region")
        region_sales = (
            filtered_df.groupby("Region")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )
        st.bar_chart(region_sales)

    with chart2:
        st.write("Profit by Category")
        category_profit = (
            filtered_df.groupby("Category")["Profit"]
            .sum()
            .sort_values(ascending=False)
        )
        st.bar_chart(category_profit)

    chart3, chart4 = st.columns(2)

    with chart3:
        st.write("Top 10 Profitable Products")
        top_products = (
            filtered_df.groupby(product_col)["Profit"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )
        st.bar_chart(top_products)

    with chart4:
        st.write("Sales by Segment")
        segment_sales = (
            filtered_df.groupby("Segment")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )
        st.bar_chart(segment_sales)

    chart5, chart6 = st.columns(2)

    with chart5:
        st.write("Top 10 Customers")
        top_customers = (
            filtered_df.groupby(customer_col)["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )
        st.bar_chart(top_customers)

    with chart6:
        st.write("Top 10 Sales Products")
        top_sales_products = (
            filtered_df.groupby(product_col)["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )
        st.bar_chart(top_sales_products)

    st.divider()

    # Download Filtered Report
    csv = filtered_df.to_csv(index=False)

    st.download_button(
        label="Download Filtered Report",
        data=csv,
        file_name="filtered_sales_report.csv",
        mime="text/csv"
    )

    st.divider()

    st.subheader("AI Business Insights")

    summary = f"""
    Total Sales: {total_sales:,.2f}
    Total Profit: {total_profit:,.2f}
    Total Orders: {total_orders}
    Average Order Value: {avg_order_value:,.2f}
    Top Profit Category: {top_category}
    Top Sales Region: {top_region}
    Top Profitable Product: {top_product}
    """

    prompt = prompt = f"""
You are a Senior Data Analyst.

Analyze the sales performance data below and provide:

### Executive Summary
### Key Insights
### Business Risks
### Growth Opportunities
### Recommendations

Important:
- Use markdown headings.
- Use bullet points.
- Do NOT generate memo format.
- Do NOT include TO, FROM, DATE, SUBJECT.
- Keep the response business-focused and concise.

Data:
Total Sales: {total_sales}
Total Profit: {total_profit}
Total Orders: {total_orders}
Average Order Value: {avg_order_value}

Top Region: {top_region}
Top Category: {top_category}
Top Product: {top_product}
"""

    if st.button("Generate AI Insights"):
        try:
            with st.spinner("Generating AI insights..."):
                insights = generate_ai_insights(prompt)

            st.success("AI Insights Generated")
            st.markdown(insights)

        except Exception:
            st.warning("Gemini quota reached. Showing fallback business insights.")

            st.markdown(f"""
### Key Insights
- Total Sales: **{total_sales:,.2f}**
- Total Profit: **{total_profit:,.2f}**
- Average Order Value: **{avg_order_value:,.2f}**
- Top Profit Category: **{top_category}**
- Top Sales Region: **{top_region}**
- Top Profitable Product: **{top_product}**

### Risks
- High discounts may reduce profitability.
- Low-performing categories may impact overall margins.
- Dependence on one top region or category can increase business risk.

### Recommendations
- Focus marketing and inventory planning on the **{top_category}** category.
- Strengthen sales strategy in the **{top_region}** region.
- Review discounting strategy to protect profit margins.
- Promote high-profit products like **{top_product}**.
""")
else:
    st.info("Please upload a sales CSV or Excel file to begin.")