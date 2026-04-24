import pandas as pd
import dash
from dash import dcc, html, dash_table, no_update
from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
import webbrowser
import threading

# Load and Clean Data
file_path = "Adidas US Sales Datasets.xlsx"
df = pd.read_excel(file_path, engine="openpyxl", skiprows=4)
df = df.dropna(axis=1, how="all")  # Remove empty columns
df.columns = df.columns.str.strip()

# Rename Date Column Dynamically
date_column = next((col for col in df.columns if "invoice date" in col.lower()), None)
if date_column:
    df.rename(columns={date_column: "Invoice Date"}, inplace=True)

# Validate Necessary Columns
required_columns = {"Invoice Date", "Total Sales", "Operating Profit", "Region", "Product"}
missing_columns = required_columns - set(df.columns)
if missing_columns:
    raise ValueError(f"Missing required columns: {missing_columns}")

# Convert Data Types Safely
df["Invoice Date"] = pd.to_datetime(df["Invoice Date"], errors="coerce")
df["Total Sales"] = pd.to_numeric(df["Total Sales"], errors="coerce").fillna(0)
df["Operating Profit"] = pd.to_numeric(df["Operating Profit"], errors="coerce").round(2)

# Initialize Dash App
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Adidas Sales Dashboard", style={"text-align": "center", "color": "white"}),

    html.Div([
        html.Label("Select Region:", style={"color": "white"}),
        dcc.Dropdown(id="region_filter", options=[{"label": r, "value": r} for r in df["Region"].dropna().unique()], clearable=True),
        html.Label("Select Product:", style={"color": "white"}),
        dcc.Dropdown(id="product_filter", options=[{"label": p, "value": p} for p in df["Product"].dropna().unique()], clearable=True),
        html.Label("Select Date Range:", style={"color": "white"}),
        dcc.DatePickerRange(id="date_filter", start_date=df["Invoice Date"].min(), end_date=df["Invoice Date"].max(), display_format="YYYY-MM-DD"),
    ], style={"width": "50%", "margin": "auto", "padding": "20px", "background-color": "rgba(255, 255, 255, 0.2)", "border-radius": "10px"}),

    dcc.Graph(id="sales_trend_chart"),
    dcc.Graph(id="scatter_sales_vs_profit"),
    dcc.Graph(id="boxplot_sales"),
    dcc.Graph(id="heatmap_correlation"),

    html.H3("Sales Data Table", style={"color": "white"}),
    dash_table.DataTable(id="sales_table", columns=[{"name": col, "id": col} for col in df.columns], page_size=10),
], style={"background": "linear-gradient(135deg, #667eea, #764ba2)", "min-height": "100vh", "padding": "20px"})


@app.callback(
    [Output("sales_trend_chart", "figure"),
     Output("scatter_sales_vs_profit", "figure"),
     Output("boxplot_sales", "figure"),
     Output("heatmap_correlation", "figure"),
     Output("sales_table", "data")],
    [Input("region_filter", "value"),
     Input("product_filter", "value"),
     Input("date_filter", "start_date"),
     Input("date_filter", "end_date")]
)
def update_dashboard(selected_region, selected_product, start_date, end_date):
    filtered_df = df.copy()

    if selected_region:
        filtered_df = filtered_df[filtered_df["Region"] == selected_region]
    if selected_product:
        filtered_df = filtered_df[filtered_df["Product"] == selected_product]
    if start_date:
        filtered_df = filtered_df[filtered_df["Invoice Date"] >= pd.to_datetime(start_date)]
    if end_date:
        filtered_df = filtered_df[filtered_df["Invoice Date"] <= pd.to_datetime(end_date)]

    if filtered_df.empty:
        empty_fig = go.Figure().update_layout(title="No Data Available", template="plotly_dark")
        return [empty_fig] * 4 + [[]]

    filtered_df = filtered_df.sort_values("Invoice Date")

    # Sales Trend Chart
    daily_sales = filtered_df.groupby("Invoice Date")["Total Sales"].sum().reset_index()
    daily_sales["7-Day Rolling Avg"] = daily_sales["Total Sales"].rolling(window=7, min_periods=1).mean()
    sales_trend = px.line(daily_sales, x="Invoice Date", y=["Total Sales", "7-Day Rolling Avg"],
                           title="Daily Sales and 7-Day Rolling Average", template="plotly_dark")

    # Scatter Chart: Sales vs Profit
    scatter_chart = px.scatter(filtered_df, x="Total Sales", y="Operating Profit", color="Product",
                               title="Sales vs Profit", template="plotly_dark")

    # Box Plot: Sales Distribution
    boxplot_sales = px.box(filtered_df, x="Product", y="Total Sales", color="Product",
                            title="Sales Distribution by Product", template="plotly_dark")

    # Correlation Heatmap
    correlation_data = filtered_df[["Total Sales", "Operating Profit"]].corr()
    heatmap = go.Figure(data=go.Heatmap(z=correlation_data.values, x=correlation_data.columns,
                                        y=correlation_data.index, colorscale="Viridis"))
    heatmap.update_layout(title="Correlation Heatmap", template="plotly_dark")

    return sales_trend, scatter_chart, boxplot_sales, heatmap, filtered_df.to_dict("records")

# Run the App
def open_browser():
    webbrowser.open("http://127.0.0.1:8050/")

if __name__ == "__main__":
    threading.Timer(2, open_browser).start()
    app.run(debug=True)
