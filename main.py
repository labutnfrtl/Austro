from core.mainLoop import mainLoop
from core.setup import setup


def main() -> None:
    """Punto de entrada principal de la aplicación Austro."""
    print("Iniciando el programa... 🚀")
    setup()
    print("Base de datos inicializada. 🚀")
    print("Iniciando el bucle principal...🔥")
    mainLoop()
    print("Bucle principal iniciado.")


if __name__ == "__main__":
    main()