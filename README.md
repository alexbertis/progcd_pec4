# Programación para la ciencia de datos. PEC4 - Análisis Liga de fútbol 1995-2025

#### Autor: Alejandro Bertinelli Salamero

## Instalación
### Python
Para poder ejecutar los ejercicios de la práctica correctamente, es necesario disponer de un entorno de Python como la 
[distribución oficial](https://www.python.org/downloads/) o [Anaconda](https://www.anaconda.com/download).

La versión en la que se ha realizado el desarrollo de los ejercicios es Python 3.12.

Se recomienda crear un entorno virtual de Python en la carpeta raíz donde se encuentra este archivo. Para crear un nuevo
entorno se puede recurrir al comando `python -m venv /ruta/carpeta/actual`, o utilizar las funcionalidades de IDEs como 
PyCharm.

### Librerías
La instalación de las librerías requeridas para ejecutar la práctica se puede realizar de forma simple con el comando 
`pip install -r requirements.txt`, ejecutándolo en un terminal en la carpeta actual. Si se desea instalar los paquetes 
por separado, la lista es la siguiente:
- Pandas (versión 3.0.3)
- Matplotlib (versión 3.10.9)

De forma adicional, para ejecutar procesos como el linting o la generación de documentación, se deben instalar las 
siguientes librerías:
- Pylint (versión 4.0.5) - necesaria para realizar linting.
- Pdoc (versión 16.0.0) - una librería más completa y cómoda que Pydoc.

En los apartados siguientes se asume que estos requisitos han sido instalados.

## Ejecución del programa
Para ejecutar el programa en sí, se debe abrir un terminal en la subcarpeta `src/` ubicada junto a este archivo. Una 
vez abierto, se puede introducir el comando `python main.py`, el cual acepta varios argumentos. 

Si no se especifica ningún argumento, se ejecutarán todos los ejercicios implementados de forma secuencial, sin 
interacción requerida excepto para cancelar las ventanas de gráficos que se muestren.

Si se especifica el argumento `--help` (es decir, `python main.py --help`), se mostrará en el terminal un mensaje de 
ayuda para usar el propio programa.

Si se especifica el argumento `--exercise <n>` (o `-ex <n>`), se ejecutarán los ejercicios hasta llegar al ejercicio 
especificado (`n`), momento en el que finalizará la ejecución tras completarse dicho ejercicio.


## Linting con Pylint
Para comprobar el nivel al cual el código sigue las normas básicas de estilo (incluyendo PEP8), se puede ejecutar Pylint
en la carpeta raíz. Para realizar un análisis de todo el código en el directorio `src/`, se puede ejecutar el comando 
`pylint --recursive=y src` desde el terminal en esta carpeta donde se encuentra el README.

## Generación de la documentación (pdoc)
La documentación en el directorio `doc/` ha sido generada mediante pdoc, con el comando 
`pdoc -o ./doc ./src/main.py ./src/config.py ./src/exercises/` ejecutado desde la carpeta donde se sitúa este archivo. 
La complejidad se debe al funcionamiento de los módulos en Python, ya que "src" en sí no es uno de ellos. 
Una vez ejecutado el comando, en la carpeta `doc` aparecerán los archivos HTML (así como el JS relacionado) generados 
con la información extraída de los docstrings. Todos ellos se pueden abrir y explorar en el navegador.

## Comprobar los tests


## Publicación en GitHub
El presente repositorio está alojado en GitHub y se puede acceder a él mediante el siguiente enlace:

https://github.com/alexbertis/progcd_pec4

Si se tiene el código fuente de forma local y se quiere publicar a un nuevo repositorio, se deben seguir los siguientes
pasos:
1. Asegurarse de tener Git instalado y [configurado para acceder a GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)
2. Asegurarse de que el repositorio está inicializado. Comando: `git init`, y para guardar los cambios `git add .` y 
`git commit -m "Commit Inicial""`
3. Crear un nuevo repositorio en GitHub siguiendo [estas instrucciones](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github#adding-a-local-repository-to-github-using-git)
4. Como se menciona en el enlace anterior, ejecutar `git remote add origin [URL_COPIADA]`
5. Subir los cambios efectuados con el comando `git push origin main`. Es posible que sea necesario ejecutar 
`git branch -M main` de forma previa.
