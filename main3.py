# Punto de entrada para la app (busca "main3.py"). Solo arranca el bot real (main.py), sin tocar nada mas.
import asyncio
import importlib

mod = importlib.import_module("main")
try:
    asyncio.run(mod.main())
except KeyboardInterrupt:
    mod.print_warning("ZX BR Ranked System stopped.")
