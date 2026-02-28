<div align="center">

# Bank Financial Dashboard

[![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Dash](https://img.shields.io/badge/Dash-2.14.0-blue?style=for-the-badge&logo=plotly)](https://plotly.com/dash/)
[![Plotly](https://img.shields.io/badge/Plotly-5.18.0-blue?style=for-the-badge&logo=plotly)](https://plotly.com/)
[![Pandas](https://img.shields.io/badge/Pandas-2.1.4-blue?style=for-the-badge&logo=pandas)](https://pandas.pydata.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

**An interactive Dash dashboard for visualizing bank financial performance from 2020 to 2025.**

[Demo](http://localhost:8050) · [Report Bug](https://github.com/your-username/your-repo/issues) · [Request Feature](https://github.com/your-username/your-repo/issues)

</div>

## Screenshot

![Screenshot](screenshot.webp)

## About The Project

This project provides a dynamic and interactive web-based dashboard built with Dash and Plotly to visualize key financial metrics of a bank from 2020 to 2025. It offers a comprehensive overview of the bank's financial health, performance trends, and balance sheet composition, enabling users to gain insights into revenue, expenses, profitability, and liquidity.

### Key Features:

*   **Key Performance Indicators (KPIs):** Displays the latest figures for Net Income, Total Assets, Return on Equity (ROE), and Loan-to-Deposit Ratio.
*   **Financial Performance Trends:** Visualizes Revenue, Expenses, and Net Income over time using a combined bar and line chart.
*   **Profitability Analysis:** Tracks ROA (Return on Assets) and ROE (Return on Equity) to assess the bank's efficiency in generating profits.
*   **Balance Sheet Overview:** Presents a stacked area chart illustrating the growth and composition of Total Assets and Total Liabilities.
*   **Liquidity Analysis:** Compares Customer Deposits and Loans Outstanding to evaluate the bank's liquidity position.
*   **Interactive Filtering:** A user-friendly year range slider allows for dynamic filtering of all visualizations and metrics, providing flexibility in data exploration.

## Tech Stack

| Category | Technology | Badge |
| :------- | :--------- | :---- |
| **Frontend** | Dash, Plotly, Dash Bootstrap Components | [![Dash](https://img.shields.io/badge/Dash-2.14.0-blue?style=for-the-badge&logo=plotly)](https://plotly.com/dash/) [![Plotly](https://img.shields.io/badge/Plotly-5.18.0-blue?style=for-the-badge&logo=plotly)](https://plotly.com/) |
| **Backend** | Python 3.11 | [![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)](https://www.python.org/) |
| **Data Processing** | Pandas | [![Pandas](https://img.shields.io/badge/Pandas-2.1.4-blue?style=for-the-badge&logo=pandas)](https://pandas.pydata.org/) |

## Architecture Diagram

```mermaid
graph TD
    A[User Browser] --> B(Dash Application)
    B --> C{Python Backend}
    C --> D[Pandas Data Processing]
    D --> E[bank_financial_mock_data.csv]
    C --> F[Plotly for Visualizations]
    B --> G[Dash Bootstrap Components for Layout]
```

## Project Structure

```
bank-financial-dashboard/
├── app.py              # Main Dash application script
├── bank_financial_mock_data.csv # Sample financial data
├── README.md           # Project README file
└── screenshot.webp     # Screenshot of the dashboard
```

## Getting Started

To get a local copy up and running, follow these simple steps.

### Prerequisites

Ensure you have Python 3.11 or higher installed.

### Installation

1.  Clone the repo:
    ```bash
    git clone https://github.com/your-username/your-repo.git
    cd bank-financial-dashboard
    ```
2.  Install Python packages:
    ```bash
    pip install dash pandas plotly dash-bootstrap-components
    ```

### Running the Dashboard

1.  Execute the Dash application:
    ```bash
    python app.py
    ```
2.  Open your web browser and navigate to `http://127.0.0.1:8050/` (or the address shown in your terminal).

## Deployment

This Dash application can be deployed on various platforms such as Heroku, AWS Elastic Beanstalk, or Docker containers. For a simple Docker deployment, you can create a `Dockerfile` similar to this:

```dockerfile
# Use an official Python runtime as a parent image
FROM python:3.11-slim-buster

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Make port 8050 available to the world outside this container
EXPOSE 8050

# Run app.py when the container launches
CMD ["python", "app.py"]
```

Remember to create a `requirements.txt` file with all your dependencies (`pip freeze > requirements.txt`).

## Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also open an issue with the tag "enhancement".

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'feat: Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## Acknowledgements

*   [Dash by Plotly](https://plotly.com/dash/)
*   [Dash Bootstrap Components](https://dash-bootstrap-components.opensource.plotly.com/)
*   [Pandas](https://pandas.pydata.org/)
*   [Shields.io](https://shields.io/)

---

_Developed by Manus AI_
