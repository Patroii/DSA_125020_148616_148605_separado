import os


def limpar():
    """Limpa o ecrã da consola (cls no Windows, clear nos outros sistemas)."""
    os.system("cls" if os.name == "nt" else "clear")


def pausa():
    """Espera que o utilizador carregue em ENTER (dá tempo para ler mensagens)."""
    input("\nPrima ENTER para continuar...")


def cabecalho(titulo):
    """Mostra um título centrado entre duas linhas de '='."""
    print('=' * 40)
    print(titulo.center(40))
    print('=' * 40)


def ler_opcao(maximo):
    """Pede um número ao utilizador e só devolve quando estiver entre 0 e maximo."""
    while True:
        try:
            opcao = int(input())
        except ValueError:
            # O utilizador escreveu texto em vez de um número
            print('Entrada inválida, introduza um número.')
            continue
        if 0 <= opcao <= maximo:
            return opcao
        print(f'Introduza um valor entre 0 e {maximo}.')