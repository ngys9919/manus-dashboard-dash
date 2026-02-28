import dash
from dash import dcc, html, Input, Output
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load data
df = pd.read_csv('/home/ubuntu/upload/bank_financial_mock_data.csv')

# Initialize the Dash app
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])

# Layout components
def create_card(title, value, id):
    return dbc.Card(
        dbc.CardBody([
            html.H5(title, className="card-title text-muted"),
            html.H3(value, id=id, className="card-text text-primary"),
        ]),
        className="mb-4 shadow-sm"
    )

app.layout = dbc.Container([
    dbc.Row([
        dbc.Col(html.H1("Bank Financial Dashboard (2020-2025)", className="text-center my-4"), width=12)
    ]),
    
    # Summary Cards
    dbc.Row([
        dbc.Col(create_card("Latest Net Income", "", "card-net-income"), width=3),
        dbc.Col(create_card("Total Assets", "", "card-assets"), width=3),
        dbc.Col(create_card("Latest ROE (%)", "", "card-roe"), width=3),
        dbc.Col(create_card("Loan to Deposit Ratio (%)", "", "card-ldr"), width=3),
    ]),
    
    # Main Charts
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Financial Performance (Revenue, Expenses, Net Income)"),
                dbc.CardBody(dcc.Graph(id='performance-chart'))
            ], className="mb-4 shadow-sm")
        ], width=8),
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Profitability Ratios (ROA, ROE)"),
                dbc.CardBody(dcc.Graph(id='profitability-chart'))
            ], className="mb-4 shadow-sm")
        ], width=4),
    ]),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Balance Sheet Composition"),
                dbc.CardBody(dcc.Graph(id='balance-sheet-chart'))
            ], className="mb-4 shadow-sm")
        ], width=6),
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Loans vs Deposits"),
                dbc.CardBody(dcc.Graph(id='loans-deposits-chart'))
            ], className="mb-4 shadow-sm")
        ], width=6),
    ]),
    
    # Filter
    dbc.Row([
        dbc.Col([
            html.Label("Select Year Range:"),
            dcc.RangeSlider(
                id='year-slider',
                min=df['Year'].min(),
                max=df['Year'].max(),
                value=[df['Year'].min(), df['Year'].max()],
                marks={str(year): str(year) for year in df['Year'].unique()},
                step=None
            )
        ], width=12, className="mb-5")
    ])
], fluid=True)

@app.callback(
    [Output('card-net-income', 'children'),
     Output('card-assets', 'children'),
     Output('card-roe', 'children'),
     Output('card-ldr', 'children'),
     Output('performance-chart', 'figure'),
     Output('profitability-chart', 'figure'),
     Output('balance-sheet-chart', 'figure'),
     Output('loans-deposits-chart', 'figure')],
    [Input('year-slider', 'value')]
)
def update_dashboard(year_range):
    filtered_df = df[(df['Year'] >= year_range[0]) & (df['Year'] <= year_range[1])]
    latest_data = filtered_df.iloc[-1]
    
    # Cards
    net_income = f"${latest_data['Net Income']:,.2f}"
    assets = f"${latest_data['Total Assets']:,.2f}"
    roe = f"{latest_data['ROE']:.2f}%"
    ldr = f"{latest_data['Loan to Deposit Ratio']:.2f}%"
    
    # Performance Chart
    fig_perf = go.Figure()
    fig_perf.add_trace(go.Scatter(x=filtered_df['Period'], y=filtered_df['Total Revenue'], name='Revenue', line=dict(color='#2c3e50', width=3)))
    fig_perf.add_trace(go.Scatter(x=filtered_df['Period'], y=filtered_df['Total Expenses'], name='Expenses', line=dict(color='#e74c3c', width=2, dash='dash')))
    fig_perf.add_trace(go.Bar(x=filtered_df['Period'], y=filtered_df['Net Income'], name='Net Income', marker_color='#27ae60', opacity=0.6))
    fig_perf.update_layout(margin=dict(l=20, r=20, t=20, b=20), hovermode="x unified", legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    
    # Profitability Chart
    fig_profit = go.Figure()
    fig_profit.add_trace(go.Scatter(x=filtered_df['Period'], y=filtered_df['ROE'], name='ROE', line=dict(color='#3498db')))
    fig_profit.add_trace(go.Scatter(x=filtered_df['Period'], y=filtered_df['ROA'], name='ROA', line=dict(color='#f1c40f')))
    fig_profit.update_layout(margin=dict(l=20, r=20, t=20, b=20), legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    
    # Balance Sheet Chart
    fig_bs = go.Figure()
    fig_bs.add_trace(go.Scatter(x=filtered_df['Period'], y=filtered_df['Total Assets'], name='Assets', stackgroup='one', fillcolor='rgba(52, 152, 219, 0.5)'))
    fig_bs.add_trace(go.Scatter(x=filtered_df['Period'], y=filtered_df['Total Liabilities'], name='Liabilities', stackgroup='two', fillcolor='rgba(231, 76, 60, 0.5)'))
    fig_bs.update_layout(margin=dict(l=20, r=20, t=20, b=20), legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    
    # Loans vs Deposits
    fig_ld = px.line(filtered_df, x='Period', y=['Customer Deposits', 'Loans Outstanding'], 
                     color_discrete_map={'Customer Deposits': '#2980b9', 'Loans Outstanding': '#d35400'})
    fig_ld.update_layout(margin=dict(l=20, r=20, t=20, b=20), legend=dict(title="", orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    
    return net_income, assets, roe, ldr, fig_perf, fig_profit, fig_bs, fig_ld

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=8050)
