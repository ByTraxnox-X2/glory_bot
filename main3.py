# Punto de entrada para la app (busca "main3.py"). Solo arranca el bot real (main.py), sin tocar nada mas.
import importlib.util
import sys

spec = importlib.util.find_spec("main")
module = importlib.util.module_from_spec(spec)
module.__name__ = "__main__"
sys.modules["__main__"] = module
spec.loader.exec_module(module)
