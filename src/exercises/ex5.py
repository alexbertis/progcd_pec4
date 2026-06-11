"""Módulo que implementa las funciones del ejercicio 5"""
import pandas as pd


def add_points(data: pd.DataFrame) -> pd.DataFrame:
    """
    Añade las columnas points_home y points_away a la tabla de resultados.
    :param data: El DataFrame original de resultados de LaLiga.
    :return: Un DataFrame con dos nuevas columnas que contienen los puntos
    ganados por cada equipo en cada partido.
    """

    def distribute_points(match_result: str):
        if match_result == 'H':
            return 3, 0
        if match_result == 'A':
            return 0, 3
        if match_result == 'D':
            return 1, 1
        return 0, 0

    result = data.copy()
    result["points_home"] = result.apply(
        lambda row: distribute_points(row["FTR"])[0], axis=1)
    result["points_away"] = result.apply(
        lambda row: distribute_points(row["FTR"])[1], axis=1)

    return result


def fun_total_points(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el total de puntos ganados por equipo en la historia de La Liga.
    :param data: El DataFrame procesado con las columnas points_home y
    points_away.
    :return: Un nuevo DataFrame con el total de puntos ganados por equipo.
    """
    # Calculamos por separado los puntos totales de local y de visitante,
    # y posteriormente añadimos ambos resultados entre sí
    total_points_home = data.groupby("HomeTeam")["points_home"].sum()
    total_points_away = data.groupby("AwayTeam")["points_away"].sum()
    points_team_total = total_points_home.add(total_points_away, fill_value=0)

    result = points_team_total.to_frame()
    result.index.name = "Team"
    return result


def alltime_winner(df_total_points: pd.DataFrame) -> str:
    """
    Encuentra el máximo de puntos ganados por equipo en la historia,
    y devuelve el nombre de dicho equipo.
    :param df_total_points: El DataFrame de puntos totales ganados por equipo.
    :return: El nombre del equipo ganador.
    """
    winner = df_total_points.loc[df_total_points.idxmax()].index[0]
    return str(winner)
