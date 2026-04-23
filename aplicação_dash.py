import plotly.express as px
import pandas as pd
from dash import Dash, html, dcc

df = pd.read_csv(r'C:\Users\MSI\Desktop\Russo\visualizacao_dados_avancada\ecommerce_estatistica.csv')


pd.set_option('display.width', None)
pd.set_option('display.max_columns', None)
print(df.head())

def cria_graficos(df):
    # Histograma
    fig1 = px.histogram(df, x='Nota', nbins=30, title='Distribuição de Notas')
    # Grafico Scatter
    fig2 = px.scatter(df, x='N_Avaliações', y='Nota', size='Preço',
                      color='Marca', hover_name='Material', size_max=60)
    # Mapa de Calor
    fig3 = px.imshow(df[['Nota', 'Preço', 'N_Avaliações', 'Desconto']].corr(),
                     text_auto=True, title='Mapa de Calor de Correlacao')
    # Grafico de Barra
    fig4 = px.bar(df, x='Nota', y='Preço', color='Material',
                  barmode='group',
                  color_discrete_sequence=px.colors.qualitative.Set2)
    # Gráfico de pizza
    fig5 = px.pie(df, names='Marca', values='Qtd_Vendidos')
    # Gráfico de Densidade
    fig6 = px.density_heatmap(df, x='Nota', y='Preço')
    # Gráfico de Regressão
    fig7 = px.scatter(df, x='Preço', y='Qtd_Vendidos_Cod', trendline='ols')
    return fig1, fig2, fig3, fig4, fig5, fig6, fig7

def cria_app(df):
    # cria App
    app = Dash(__name__)

    fig1, fig2, fig3, fig4, fig5, fig6, fig7 = cria_graficos(df)

    app.layout = html.Div([
        dcc.Graph(figure=fig1),
        dcc.Graph(figure=fig2),
        dcc.Graph(figure=fig3),
        dcc.Graph(figure=fig4),
        dcc.Graph(figure=fig5),
        dcc.Graph(figure=fig6),
        dcc.Graph(figure=fig7)
    ])
    return app

df = pd.read_csv(r'C:\Users\MSI\Desktop\Russo\visualizacao_dados_avancada\ecommerce_estatistica.csv')

# Executa App
if __name__ == '__main__':
    app = cria_app(df)
    app.run(debug=True, port=8051)  # Default 8050




