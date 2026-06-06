import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
from dash import Dash, dcc, html

# ============================================================
# LEITURA DOS DADOS
# ============================================================

df = pd.read_csv("ecommerce_estatistica.csv")

# Remover linhas com valores ausentes nas colunas principais usadas nos gráficos
colunas_principais = [
    "Nota",
    "N_Avaliações",
    "Desconto",
    "Preço",
    "Marca",
    "Material",
    "Gênero",
    "Qtd_Vendidos_Cod"
]

df = df.dropna(subset=colunas_principais)

# ============================================================
# CRIAÇÃO DOS GRÁFICOS
# ============================================================

fig_histograma = px.histogram(
    df,
    x="Preço",
    nbins=30,
    title="Distribuição dos Preços dos Produtos",
    labels={"Preço": "Preço do Produto"}
)

fig_histograma.update_layout(
    xaxis_title="Preço",
    yaxis_title="Quantidade de Produtos"
)

fig_dispersao = px.scatter(
    df,
    x="Preço",
    y="N_Avaliações",
    color="Gênero",
    title="Relação entre Preço e Número de Avaliações",
    labels={
        "Preço": "Preço",
        "N_Avaliações": "Número de Avaliações",
        "Gênero": "Gênero"
    },
    hover_data=["Título", "Marca"]
)

colunas_correlacao = [
    "Nota",
    "N_Avaliações",
    "Desconto",
    "Preço",
    "Nota_MinMax",
    "N_Avaliações_MinMax",
    "Desconto_MinMax",
    "Preço_MinMax",
    "Qtd_Vendidos_Cod",
    "Marca_Freq",
    "Material_Freq"
]

matriz_corr = df[colunas_correlacao].corr()

fig_mapa_calor = px.imshow(
    matriz_corr,
    text_auto=True,
    title="Mapa de Calor das Correlações",
    labels=dict(color="Correlação")
)

top_marcas = df["Marca"].value_counts().head(10).reset_index()
top_marcas.columns = ["Marca", "Quantidade"]

fig_barra = px.bar(
    top_marcas,
    x="Quantidade",
    y="Marca",
    orientation="h",
    title="Top 10 Marcas com Mais Produtos",
    labels={
        "Quantidade": "Quantidade de Produtos",
        "Marca": "Marca"
    }
)

fig_barra.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

genero_counts = df["Gênero"].value_counts().head(8).reset_index()
genero_counts.columns = ["Gênero", "Quantidade"]

fig_pizza = px.pie(
    genero_counts,
    names="Gênero",
    values="Quantidade",
    title="Distribuição dos Produtos por Gênero"
)

fig_densidade = ff.create_distplot(
    [df["Preço"].dropna()],
    group_labels=["Preço"],
    show_hist=False
)

fig_densidade.update_layout(
    title="Gráfico de Densidade dos Preços",
    xaxis_title="Preço",
    yaxis_title="Densidade"
)

fig_regressao = px.scatter(
    df,
    x="N_Avaliações",
    y="Qtd_Vendidos_Cod",
    trendline="ols",
    title="Regressão entre Número de Avaliações e Quantidade Vendida",
    labels={
        "N_Avaliações": "Número de Avaliações",
        "Qtd_Vendidos_Cod": "Quantidade Vendida Codificada"
    },
    hover_data=["Título", "Marca", "Preço"]
)

# ============================================================
# APLICAÇÃO DASH
# ============================================================

app = Dash(__name__)

app.layout = html.Div(
    style={
        "fontFamily": "Arial, sans-serif",
        "backgroundColor": "#f5f5f5",
        "padding": "20px"
    },
    children=[
        html.H1(
            "Dashboard de E-commerce",
            style={
                "textAlign": "center",
                "color": "#222"
            }
        ),

        html.P(
            "Aplicação Dash criada para visualizar os principais gráficos do projeto de análise de dados de e-commerce.",
            style={
                "textAlign": "center",
                "fontSize": "18px"
            }
        ),

        html.Div(
            style={
                "display": "grid",
                "gridTemplateColumns": "1fr 1fr",
                "gap": "20px"
            },
            children=[
                html.Div(dcc.Graph(figure=fig_histograma), style={"backgroundColor": "white", "padding": "10px", "borderRadius": "8px"}),
                html.Div(dcc.Graph(figure=fig_dispersao), style={"backgroundColor": "white", "padding": "10px", "borderRadius": "8px"}),
                html.Div(dcc.Graph(figure=fig_mapa_calor), style={"backgroundColor": "white", "padding": "10px", "borderRadius": "8px"}),
                html.Div(dcc.Graph(figure=fig_barra), style={"backgroundColor": "white", "padding": "10px", "borderRadius": "8px"}),
                html.Div(dcc.Graph(figure=fig_pizza), style={"backgroundColor": "white", "padding": "10px", "borderRadius": "8px"}),
                html.Div(dcc.Graph(figure=fig_densidade), style={"backgroundColor": "white", "padding": "10px", "borderRadius": "8px"}),
            ]
        ),

        html.Div(
            dcc.Graph(figure=fig_regressao),
            style={
                "backgroundColor": "white",
                "padding": "10px",
                "borderRadius": "8px",
                "marginTop": "20px"
            }
        )
    ]
)

if __name__ == "__main__":
    app.run(debug=True)
