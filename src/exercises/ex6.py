"""Módulo que implementa las funciones del ejercicio 6"""
import matplotlib.pyplot as plt
import pandas as pd


def fun_total_goals(data: pd.DataFrame) -> tuple[int, int, int]:
    """
    Calcula los totales de goles del dataset (local, visitante, y total)
    :param data: El DataFrame original de resultados de LaLiga.
    :return: Un tuple con los valores totales de local, visitante, y suma.
    """
    total_home = data["FTHG"].sum()
    total_away = data["FTAG"].sum()
    return total_home, total_away, total_home + total_away


def fun_total_goals_by_team(data: pd.DataFrame) -> (
        tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]):
    """
    Calcula los totales de goles por equipo en local, visitante, y total.
    :param data: El DataFrame original de resultados de LaLiga.
    :return: Un tuple con las tablas de goles por equipo local, visitante,
    y totales por equipo.
    """
    team_goals_home = data.groupby("HomeTeam")["FTHG"].sum().to_frame()
    team_goals_away = data.groupby("AwayTeam")["FTAG"].sum().to_frame()
    team_goals_home.rename(columns={"FTHG": "total_goals"}, inplace=True)
    team_goals_away.rename(columns={"FTAG": "total_goals"}, inplace=True)
    team_goals_home.index.name = "Team"
    team_goals_away.index.name = "Team"
    goals_team_total = team_goals_home.add(team_goals_away, fill_value=0)

    return team_goals_home, team_goals_away, goals_team_total


def fun_summary_1996_2025(points_by_team: pd.DataFrame,
                          home_goals_by_team: pd.DataFrame,
                          away_goals_by_team: pd.DataFrame,
                          total_goals_by_team: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa las estadísticas de goles y puntos de cada equipo en una sola tabla.
    :param points_by_team: La tabla de puntos por equipo generada en el
    ejercicio 5
    :param home_goals_by_team: La tabla de goles totales por equipo (local)
    :param away_goals_by_team: La tabla de goles totales por equipo (visitante)
    :param total_goals_by_team: La tabla de goles totales por equipo (total)
    :return: Una tabla combinada (Merge/Join) con todas las estadísticas de
    cada equipo
    """
    result = points_by_team.copy()
    result.rename(columns={0: "total_points"}, inplace=True)
    home_goals_by_team.rename(columns={"total_goals": "home_goals"},
                              inplace=True)
    away_goals_by_team.rename(columns={"total_goals": "away_goals"},
                              inplace=True)
    result = result.merge(home_goals_by_team, on="Team")
    result = result.merge(away_goals_by_team, on="Team")
    result = result.merge(total_goals_by_team, on="Team")
    return result


def podium(summary: pd.DataFrame) -> plt.Figure:
    """
    Genera y muestra el gráfico de podium (barras) en base al total de puntos
    históricos de cada equipo.
    :param summary: La tabla con las cifras de puntos totales, etc. por equipo.
    :return: Un objeto Figure de Matplotlib con el podium generado.
    """
    top_teams = summary.sort_values("total_points", ascending=False)[:3]
    x = [-1, 0, 1]
    x_labels = [top_teams.index[1], top_teams.index[0], top_teams.index[2]]
    y = [4.5, 7, 3]
    fig = plt.figure()
    plt.bar(x, y, color=["blue", "red", "green"])
    plt.xticks(x, labels=x_labels)
    plt.yticks([])
    plt.title("Podium of best historical teams by points")
    plt.show()
    return fig
