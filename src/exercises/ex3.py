"""Módulo que implementa las funciones del ejercicio 3"""
import matplotlib.pyplot as plt
import pandas as pd


def goals_distribution(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Calcula la distribución de goles como local y como visitante.
    :param data: El DataFrame original de resultados de LaLiga.
    :return: Dos DataFrames con la distribución de goles de equipos locales y
    visitantes, respectivamente.
    """
    distribution_home = data.groupby("FTHG").size()
    distribution_away = data.groupby("FTAG").size()

    return distribution_home.to_frame(), distribution_away.to_frame()


def plot_goals_distribution(
        distr_goals_home: pd.DataFrame, distr_goals_away: pd.DataFrame) -> (
        plt.Figure):
    """
    Genera y muestra dos histogramas que muestran
    :param distr_goals_home: La tabla de origen de datos con los nombres y
    totales de partidos jugados por equipo.
    :return: Un objeto Figure de Matplotlib con el gráfico lineal generado.
    """
    fig = plt.figure()
    plt.plot(distr_goals_home.index, distr_goals_home.values)
    plt.plot(distr_goals_away.index, distr_goals_away.values)
    plt.xlabel("Number of goals scored")
    plt.ylabel("Number of matches")
    plt.legend(["Home", "Away"])
    plt.title("Goal number distribution for home and away teams")
    plt.show()
    return fig
