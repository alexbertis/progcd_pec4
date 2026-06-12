"""Módulo que incluye la configuración con el nombre y fecha de ejecución"""
from datetime import datetime


global nom_alumne
global date_time
nom_alumne = "Alejandro Bertinelli Salamero"
date_time = datetime.now().strftime('%Y%m%d_%H%M%S')
