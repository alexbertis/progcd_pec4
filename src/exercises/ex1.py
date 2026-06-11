"""Módulo que implementa las funciones del ejercicio 1"""
import matplotlib.pyplot as plt
import pandas as pd


def load_and_eda(file: str) -> pd.DataFrame:
    """
    Lee y elimina ciertas columnas del archivo CSV especificado, mostrando en
    consola las 10 primeras y 10 últimas filas de la tabla resultante, así como
    un resumen de la misma.
    :param file: La ruta relativa del archivo .csv a leer
    :return: Un dataframe de pandas con el dataset las columnas
    """
    df = pd.read_csv(file)
    # Eliminamos las columnas (eje 1) especificadas
    df.drop(['HTHG', 'HTAG', 'HTR'], axis=1, inplace=True)

    print("Primeras 10 filas:")
    print(df.head(10).to_string())
    print("\n\nÚltimas 10 filas:")
    print(df.tail(10).to_string())
    print("\n\nInformación general:")
    df.info()

    return df


def plot_home_away_goals(data: pd.DataFrame) -> plt.Figure:
    """
    Genera una gráfica con dos columnas, la primera mostrando el boxplot del
    número de goles de equipos locales, y la segunda mostrando la estadística
    para equipos visitantes.
    :param data: Los datos de origen para generar las gráficas
    :return: La gráfica compuesta resultante
    """
    fig, axs = plt.subplots(nrows=1, ncols=2)
    fig.subplots_adjust(left=0.1, right=0.9, top=0.9, bottom=0.1,
                        wspace=0.4, hspace=0.1)
    x_home = data["FTAG"]
    axs[0].boxplot(x_home)
    axs[0].set_ylabel("Number of goals")
    axs[0].set_title("Home team number of goals")
    x_away = data["FTHG"]
    axs[1].boxplot(x_away)
    axs[1].set_ylabel("Number of goals")
    axs[1].set_title("Away team number of goals")
    plt.show()
    return fig
