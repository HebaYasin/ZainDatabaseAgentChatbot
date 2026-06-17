import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from itertools import combinations
from dash import Dash, dcc, html, Input, Output


df = pd.read_csv("data.csv", low_memory=False)

num_cols = [
    'Hotspot Devices In Use', 'Max Wireless Devices', 'Total APs',
    'Number of Huawei APs', 'Number of Third-Party Route APs', 'Number of Third-Party Bridge APs',
    'Number of Third-Party Unknown APs', '2.4G Usage Rate', '5G Usage Rate',
    'Average Uplink Rate', 'Average Downlink Rate', 'Online Duration',
    'Average 2.4G RSSI', 'Average 5G RSSI', 'Traffic', 'Wi-Fi Usage Duration',
    'Maximum Uplink Rate', 'Maximum Downlink Rate', 'Tenant ID'
]
cat_cols = [
    'Possible Root Cause', 'Suggestion', 'Status', 'Severity', 'Subscribed Bandwidth',
    'Service Bearing Capability', 'Coverage and Roaming', 'Root Cause of Poor Coverage and Roaming',
    'Root Cause for Bandwidth Unattainable', 'Level of Service Bearing Capability Unattainable',
    'Root Cause for Service Bearing Capability Unattainable', 'Networking Type', 'Issue ID',
    'Issue Paras', 'Issue Name', 'Vendor', 'STA Type', 'Model', 'Access Mode',
    'Gateway SN', 'Subnet Name Path'
]

lst = ['Hotspot Devices In Use', 'Max Wireless Devices', 'Total APs',
    'Number of Huawei APs', 'Number of Third-Party Route APs', 'Number of Third-Party Bridge APs',
    'Number of Third-Party Unknown APs', '2.4G Usage Rate', '5G Usage Rate',
    'Average Uplink Rate', 'Average Downlink Rate', 'Online Duration',
    'Average 2.4G RSSI', 'Average 5G RSSI', 'Traffic', 'Wi-Fi Usage Duration',
    'Maximum Uplink Rate', 'Maximum Downlink Rate', 'Tenant ID','Possible Root Cause', 'Suggestion', 'Status', 'Severity', 'Subscribed Bandwidth',
    'Service Bearing Capability', 'Coverage and Roaming', 'Root Cause of Poor Coverage and Roaming',
    'Root Cause for Bandwidth Unattainable', 'Level of Service Bearing Capability Unattainable',
    'Root Cause for Service Bearing Capability Unattainable', 'Networking Type', 'Issue ID',
    'Issue Paras', 'Issue Name', 'Vendor', 'STA Type', 'Model', 'Access Mode',
    'Gateway SN', 'Subnet Name Path'
]

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Data Visualizer", style={"textAlign": "center"}),

    html.Label("Select a Column:"),
    dcc.Dropdown(
        id='column-dropdown',
        options=[{"label": col, "value": col} for col in lst],
        multi=True
    ),

    html.Div(id='plots-output')
])


@app.callback(
    Output('plots-output', 'children'),
    Input('column-dropdown', 'value')
)
def update_plots(selected_cols):
    if not selected_cols:
        return html.Div("Select at least one column to view visualizations.")

    figs = []

    # Univariate
    for col in selected_cols:
        if col in num_cols and col in df.columns:
            figs.append(dcc.Graph(figure=px.histogram(df, x=col, nbins=30, title=f"Histogram of {col}")))
            figs.append(dcc.Graph(figure=px.box(df, y=col, title=f"Boxplot of {col}")))
        elif col in cat_cols and col in df.columns:
            counts_df = df[col].value_counts().reset_index()
            counts_df.columns = [col, 'count']
            figs.append(dcc.Graph(figure=px.bar(counts_df, x=col, y='count', title=f"Bar chart of {col}")))
            if df[col].nunique() <= 10:
                figs.append(dcc.Graph(figure=px.pie(df, names=col, title=f"Pie chart of {col}")))

    # Bivariate Cat–Cat
    for col1, col2 in combinations(selected_cols, 2):
        if col1 in cat_cols and col2 in cat_cols:
            if df[col1].nunique() <= 8 and df[col2].nunique() <= 8:
                cross_tab = pd.crosstab(df[col1], df[col2])
                figs.append(dcc.Graph(figure=px.imshow(cross_tab, text_auto=True,
                                                       title=f"Heatmap: {col1} vs {col2}")))

    # Bivariate Cat–Num
    for col1 in selected_cols:
        for col2 in selected_cols:
            if col1 in cat_cols and col2 in num_cols:
                if df[col1].nunique() <= 10:
                    figs.append(dcc.Graph(figure=px.box(df, x=col1, y=col2,
                                                        title=f"Boxplot: {col2} by {col1}")))
                    figs.append(dcc.Graph(figure=px.violin(df, x=col1, y=col2, box=True,
                                                           title=f"Violin: {col2} by {col1}")))

    # Bivariate Num–Num
    for col1, col2 in combinations(selected_cols, 2):
        if col1 in num_cols and col2 in num_cols:
            figs.append(dcc.Graph(figure=px.scatter(df, x=col1, y=col2,
                                                    title=f"Scatter: {col1} vs {col2}")))

    # Multivariate Examples
    if any(col in num_cols for col in selected_cols):
        corr = df[num_cols].corr()
        figs.append(dcc.Graph(figure=px.imshow(corr, text_auto=True,
                                               title="Correlation Heatmap")))

    if len([c for c in selected_cols if c in num_cols]) >= 3:
        nc = [c for c in selected_cols if c in num_cols][:3]
        figs.append(dcc.Graph(figure=px.scatter_3d(df, x=nc[0], y=nc[1], z=nc[2],
                                                   color=cat_cols[0] if cat_cols else None,
                                                   title="3D Scatter Example")))

    if len([c for c in selected_cols if c in num_cols]) >= 4:
        nc = [c for c in selected_cols if c in num_cols][:4]
        figs.append(dcc.Graph(figure=px.scatter(df, x=nc[0], y=nc[1], size=nc[2], color=nc[3],
                                                title="Bubble Chart Example")))

    return figs


if __name__ == '__main__':
    app.run(debug=True)
