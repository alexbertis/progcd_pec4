"""
Módulo principal que ejecuta los ejercicios especificados por el usuario.
Guarda los gráficos generados en el disco si es preciso.
Autor: Alejandro Bertinelli Salamero
"""
import argparse
from argparse import ArgumentError

import pandas as pd

import config
from exercises import ex1, ex2, ex3, ex4, ex5, ex6


def initialize_arguments() -> argparse.Namespace:
    """
    Procesa los argumentos de entrada (a través de la consola), incluyendo la
    opción de ayuda, y devuelve los valores listos para usar.
    :return: Un objeto "Namespace" con los valores de los argumentos de entrada.
    """
    parser = argparse.ArgumentParser(prog="Solución PEC4",
                                     description="Solución a la PEC4 de la "
                                                 "asignatura de Programación "
                                                 "para la ciencia de datos",
                                     add_help=True)

    parser.add_argument('-ex', '--exercise', type=int, default=None,
                        help="Selección del ejercicio que se debe ejecutar ("
                             "se ejecutarán todos los ejercicios anteriores)")

    return parser.parse_args()


def exercise_1() -> pd.DataFrame:
    """
    Función que ejecuta todos los elementos del ejercicio 1.
    :return: La tabla de datos cargada.
    """
    print("\n\n---- EJERCICIO 1----")
    loaded_data = ex1.load_and_eda("data/LaLiga_Matches.csv")
    figure = ex1.plot_home_away_goals(loaded_data)
    figure.savefig(
        f"img/grafica_ex1_{config.nom_alumne}_{config.date_time}.png")
    return loaded_data


def exercise_2(data: pd.DataFrame) -> None:
    """
    Función que ejecuta todos los elementos del ejercicio 2.
    :param data: Los datos cargados en el ejercicio 1.
    """
    matches_team_total = ex2.total_matches(data)
    # Mostramos en consola los primeros 10 registros
    print("\n\n---- EJERCICIO 2----")
    print("Primeros 10 resultados:")
    print(matches_team_total.head(10).to_string())
    # Encontramos el máximo de partidos jugados y filtramos la tabla para
    # mostrar solo aquellas filas cuyo valor coincide exactamente
    max_matches = matches_team_total["Count"].max()
    print("\n\nEquipos que han estado siempre en Primera División:")
    print(matches_team_total[matches_team_total["Count"] == max_matches]
          .to_string())

    # Generamos y guardamos el gráfico
    figure = ex2.plot_matches_team_total(matches_team_total)
    figure.savefig(
        f"img/grafica_ex2_{config.nom_alumne}_{config.date_time}.png")


def exercise_3(data: pd.DataFrame) -> None:
    """
    Función que ejecuta todos los elementos del ejercicio 3.
    :param data: Los datos cargados en el ejercicio 1.
    """
    distribution_home, distribution_away = ex3.goals_distribution(data)
    # Mostramos en consola los primeros 10 registros
    print("\n\n---- EJERCICIO 3----")
    print("Distribución goles de equipo local:")
    print(distribution_home.to_string())
    print("\n\nDistribución goles de equipo visitante:")
    print(distribution_away.to_string())

    # Generamos y guardamos el gráfico
    figure = ex3.plot_goals_distribution(distribution_home, distribution_away)
    figure.savefig(
        f"img/grafica_ex3_{config.nom_alumne}_{config.date_time}.png")


def exercise_4(data: pd.DataFrame) -> None:
    """
    Función que ejecuta todos los elementos del ejercicio 4.
    :param data: Los datos cargados en el ejercicio 1.
    """
    ftr = ex4.FTR(data)
    print("\n\n---- EJERCICIO 4----")
    print("Cantidad de partidos con victoria local, victoria visitante o "
          "empate:")
    print(ftr.to_string())
    print("\n\nPorcentaje de victorias locales respecto al total:")
    pct_victory_home = int(ftr.loc["home", 0]) * 100 / ftr.sum()[0]
    print(f"{pct_victory_home:.2f}%")

    # Generamos y guardamos el gráfico
    figure = ex4.plot_FTR(ftr)
    figure.savefig(
        f"img/grafica_ex4_{config.nom_alumne}_{config.date_time}.png")


def exercise_5(data: pd.DataFrame) -> None:
    """
    Función que ejecuta todos los elementos del ejercicio 5.
    :param data: Los datos cargados en el ejercicio 1.
    """
    matches_points = ex5.add_points(data)
    # Mostramos en consola los primeros 10 registros
    print("\n\n---- EJERCICIO 5----")
    print("Adición de points_home y points_away - Primeros 10 resultados:")
    print(matches_points.head(10).to_string())

    global total_points_per_team
    total_points_per_team = ex5.fun_total_points(matches_points)
    print("\n\nPuntos totales por equipo - Primeros 10 resultados:")
    print(total_points_per_team.head(10).to_string())

    winner = ex5.alltime_winner(total_points_per_team)
    print("\n\nGanador de la liga histórica:")
    print(winner)


def exercise_6(data: pd.DataFrame) -> None:
    """
    Función que ejecuta todos los elementos del ejercicio 6. Necesita que el
    ejercicio 5 se haya ejecutado.
    :param data: Los datos cargados en el ejercicio 1.
    """
    matches_points = ex6.fun_total_goals(data)
    print("\n\n---- EJERCICIO 6----")
    print("Goles totales:")
    print("Local:", matches_points[0], "- Visitante:", matches_points[1],
          "- Total:", matches_points[2])

    home_goals, away_goals, total_goals = ex6.fun_total_goals_by_team(data)
    print("\n\nGoles totales por equipo (total) - Primeros "
          "10 resultados:")
    print(total_goals.head(10).to_string())

    summary_1996_2025 = ex6.fun_summary_1996_2025(total_points_per_team,
                                                  home_goals, away_goals,
                                                  total_goals)
    print("\n\nPuntos totales por equipo - Primeros 10 resultados:")
    print(summary_1996_2025.head(10).to_string())

    podium_figure = ex6.podium(summary_1996_2025)
    podium_figure.savefig(
        f"img/grafica_ex6_{config.nom_alumne}_{config.date_time}.png")


if __name__ == "__main__":
    args = initialize_arguments()

    exercise_functions = [exercise_1, exercise_2, exercise_3, exercise_4,
                          exercise_5, exercise_6]
    # Tomamos los n primeros ejercicios, determinando n en base a la entrada
    # del usuario (si es que se especifica)
    max_index = len(exercise_functions)
    if args.exercise is not None:
        if args.exercise < 1:
            raise ArgumentError(
                args.exercise,
                "El número de ejercicio, si se especifica, debe ser "
                "mayor que 0")
        max_index = min(max_index, args.exercise)

    starting_data = exercise_1()
    functions_to_run = exercise_functions[1:max_index]

    for function in functions_to_run:
        function(data=starting_data)
