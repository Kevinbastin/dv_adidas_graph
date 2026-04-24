Adidas Sales Dashboard

A comprehensive web-based analytics dashboard for Adidas US Sales data built with Dash and Plotly.

Features

- Interactive sales trend visualization with 7-day rolling average
- Regional and product filtering
- Date range selection
- Sales vs profit scatter plot analysis
- Sales distribution analysis by product
- Correlation heatmap
- Data table with pagination

Requirements

- Python 3.10+
- pandas
- dash
- plotly
- openpyxl

Installation

Clone the repository:

git clone https://github.com/Kevinbastin/dv_adidas_graph.git
cd dv_adidas_graph

Create a virtual environment:

python3 -m venv dv1
source dv1/bin/activate

On Windows:

python3 -m venv dv1
dv1\Scripts\activate

Install dependencies:

pip install pandas dash plotly openpyxl

Setup

Before running the application, ensure you have the Adidas US Sales dataset file in the project root directory:

Adidas US Sales Datasets.xlsx

Update the file_path variable in app.py if your dataset has a different name or location.

Running the Application

Activate the virtual environment:

source dv1/bin/activate

On Windows:

dv1\Scripts\activate

Run the application:

python app.py

The application will automatically open in your default web browser at http://127.0.0.1:8050/

Project Structure

app.py - Main application file containing all dashboard logic
README.md - Project documentation
requirements.txt - Python dependencies

Dashboard Components

Sales Trend Chart - Displays daily sales with 7-day rolling average
Scatter Plot - Shows relationship between sales and operating profit
Box Plot - Visualizes sales distribution by product
Correlation Heatmap - Displays correlation between numerical metrics
Data Table - Interactive table with pagination for detailed sales data

Filters

Region Filter - Select specific regions or view all
Product Filter - Filter by product type
Date Range Picker - Select custom date ranges for analysis

Data Processing

The application performs the following operations on the dataset:

Removes empty columns
Strips whitespace from column names
Dynamically identifies and renames the date column
Converts data types appropriately
Validates presence of required columns

Technical Details

Built with Dash - Python framework for building web applications
Plotly - For interactive visualizations
Pandas - For data manipulation and analysis
Flask - Backend web framework
Bootstrap styling for responsive design

License

This project is open source and available under the MIT License.

Author

Kevin Bastin

Contributing

Contributions are welcome. Please fork the repository and submit a pull request for any improvements.

Support

For issues or questions, please open an issue on the GitHub repository.
