import argparse
from argparse import ArgumentError

import config
from exercises import ex1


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


def exercise_1() -> None:
    """
    Función que ejecuta todos los elementos del ejercicio 1.
    """
    loaded_data = ex1.load_and_eda("data/LaLiga_Matches.csv")
    figure = ex1.plot_home_away_goals(loaded_data)
    figure.savefig(
        f"img/grafica_ex1_{config.nom_alumne}_{config.date_time}.png")


if __name__ == "__main__":
    args = initialize_arguments()

    exercise_functions = [exercise_1]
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

    functions_to_run = exercise_functions[:max_index]

    for function in functions_to_run:
        function()
