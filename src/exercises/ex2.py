"""Módulo que implementa las funciones del ejercicio 2"""
import matplotlib.pyplot as plt
import pandas as pd


def total_matches(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el número total de partidos jugados por equipo en todo el dataset.
    :param data: El DataFrame original de resultados de LaLiga.
    :return: Un DataFrame modificado donde "Count" refleja el número total de
    partidos jugados.
    """
    # Calculamos por separado los partidos totales de local y de visitante,
    # y posteriormente añadimos ambos resultados entre sí
    total_as_home = data.groupby("HomeTeam").size()
    total_as_away = data.groupby("AwayTeam").size()
    matches_team_total = total_as_home.add(total_as_away, fill_value=0)

    # Asignamos un nombre lógico a las columnas
    matches_team_total = matches_team_total.reset_index(name='Count').rename(
        columns={'HomeTeam': 'Team'})
    return matches_team_total


def plot_matches_team_total(matches_team_total: pd.DataFrame) -> plt.Figure:
    """
    Genera y muestra un gráfico de barras con los distintos equipos en el eje
    horizontal y sus respectivos totales de partidos jugados en el eje
    vertical.
    :param matches_team_total: La tabla de origen de datos con los nombres y
    totales de partidos jugados por equipo.
    :return: Un objeto Figure de Matplotlib con la gráfica de barras generada.
    """
    fig = plt.figure(figsize=(11, 6))
    plt.bar(matches_team_total["Team"], matches_team_total["Count"])
    plt.xticks(rotation=45, ha='right', fontsize='small')
    plt.xlabel("Football Team")
    plt.ylabel("Number of games")
    plt.title("Total number of games played per team")
    plt.show()
    return fig
