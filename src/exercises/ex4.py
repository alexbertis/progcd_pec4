"""Módulo que implementa las funciones del ejercicio 4"""
import matplotlib.pyplot as plt
import pandas as pd


def FTR(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el número de victorias locales, visitantes, y empates en total.
    :param data: El DataFrame original de resultados de LaLiga.
    :return: Un DataFrame que contiene el número de partidos con victoria
    local, el número de partidos con victoria visitante, y el número de
    partidos empatados.
    """
    victory_home = data[data["FTHG"] > data["FTAG"]].shape[0]
    victory_away = data[data["FTHG"] < data["FTAG"]].shape[0]
    draw = data[data["FTHG"] == data["FTAG"]].shape[0]

    result = pd.DataFrame(data=[victory_home, victory_away, draw],
                          index=["home", "away", "draw"])

    return result


def plot_FTR(ftr: pd.DataFrame) -> plt.Figure:
    """
    Genera y muestra el gráfico de barras de las victorias del equipo local,
    visitante y empates.
    :param ftr: La tabla con las cifras de victorias de cada lado/empates.
    :return: Un objeto Figure de Matplotlib con la gráfica de barras generada.
    """
    fig = plt.figure()
    plt.bar(ftr.index, ftr.values[:, 0])
    plt.ylabel("Number of matches")
    plt.title("Total of home team wins, away team wins, and draws")
    plt.show()
    return fig
