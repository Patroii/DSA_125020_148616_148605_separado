from arcade import Arcade


def main():
    """Arranca o Arcade e termina com uma mensagem se o utilizador carregar em Ctrl+C."""
    try:
        Arcade().executar()
    except KeyboardInterrupt:
        print("\nPrograma terminado.")


if __name__ == "__main__":
    main()