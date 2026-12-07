# Punto de entrada para la app (busca "main3.py"). Solo arranca el bot real (main.py), sin tocar nada mas.
import runpy
runpy.run_path("main.py", run_name="__main__")
