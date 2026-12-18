from cProfile import label

from dash import Dash,dcc,html,Input,Output
import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
df=sns.load_dataset('iris')
app=Dash(__name__)
app.layout=html.Div([
    html.H1("Hello My name is Dash"),
    dcc.Dropdown(
        options=[{'label':'setosa','value':
            'setosa'}],value='setosa',id='drop',
    ),
    dcc.Graph(id='graph')
])
@app.callback(
    Output('graph', 'figure'),
    Input('drop','value'),
)
def func(species):
    sl=df[df['species']==species]
    fig=px.scatter(x=sl['sepal_length'],y=sl['petal_length'])
    return fig

if __name__=="__main__":
    app.run(debug=True)
