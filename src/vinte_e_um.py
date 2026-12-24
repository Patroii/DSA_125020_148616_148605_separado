import random
import os

ALVO = 21
MAX_NUMERO = 10
LIMITE_COMPUTADOR = 17

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def get_name():
    return "Vinte e Um"


def get_instructions():
    return (
        f"OBJETIVO: chegar o mais perto possível de {ALVO} sem ultrapassar.\n"
        f"REGRAS: começas com 2 números entre 1 e {MAX_NUMERO}. Em cada turno podes "
        "pedir outro número ou parar. Se passares de "
        f"{ALVO}, perdes. Quando paras, o computador tira números até chegar "
        f"a {LIMITE_COMPUTADOR} ou mais.\n"
        "INTERAÇÃO: escolhe 1 (pedir número) ou 2 (parar).\n"
        "VITÓRIA: ficares mais perto de 21 do que o computador, ou o computador "
        "passar de 21. DERROTA: passares de 21 ou o computador ficar mais perto.\n"
        "EMPATE: totais iguais.\n"
        "PONTUAÇÃO: vitória = 5 pontos por cada ponto do teu total "
        "(21 vale 105); empate = 50 pontos; derrota = 0 pontos."
    )


def tirar_numero():
    return random.randint(1, MAX_NUMERO)


def ler_escolha():
    """Pede 1 (pedir) ou 2 (parar) e só devolve quando for válido."""
    while True:
        try:
            escolha = int(input("Escolha: "))
        except ValueError:
            print("Entrada inválida, introduza um número.")
            continue
        if escolha in (1, 2):
            return escolha
        print("Introduza 1 ou 2.")


def jogada_computador():
    """O computador tira números até chegar ao limite. Devolve o seu total."""
    total = 0
    print("\nVez do computador...")
    while total < LIMITE_COMPUTADOR:
        numero = tirar_numero()
        total += numero
        print(f"O computador tirou {numero} (total: {total})")
    return total


def calcular_pontuacao(resultado, total):
    """Vitória: 5 pontos por ponto do total. Empate: 50. Derrota: 0."""
    if resultado == "vitoria":
        return total * 5
    if resultado == "empate":
        return 50
    return 0


def play():
    # Começa com 2 números
    total = tirar_numero() + tirar_numero()
    print(f"\nComeças com {total}.")

    # Turno do jogador: pede números até parar ou chegar/passar de 21
    while total < ALVO:
        print(f"\nTotal atual: {total}")
        print("1- Pedir outro número\n2- Parar")
        if ler_escolha() == 2:
            break
        numero = tirar_numero()
        total += numero
        limpar()
        print(f"Tiraste {numero}.")

    # Passou de 21: perde logo
    if total > ALVO:
        print(f"\nTotal: {total}. Passaste de {ALVO}! Perdeste.")
        pontuacao = calcular_pontuacao("derrota", total)
        print(f"Pontuação: {pontuacao}")
        return pontuacao

    if total == ALVO:
        print(f"\nChegaste a {ALVO}!")
    else:
        print(f"\nParaste com {total}.")

    # Turno do computador
    total_pc = jogada_computador()

    if total_pc > ALVO:
        print(f"\nO computador passou de {ALVO}. Ganhaste!")
        resultado = "vitoria"
    elif total > total_pc:
        print(f"\nTu: {total} | Computador: {total_pc}. Ganhaste!")
        resultado = "vitoria"
    elif total == total_pc:
        print(f"\nTu: {total} | Computador: {total_pc}. Empate.")
        resultado = "empate"
    else:
        print(f"\nTu: {total} | Computador: {total_pc}. Perdeste.")
        resultado = "derrota"

    pontuacao = calcular_pontuacao(resultado, total)
    print(f"Pontuação: {pontuacao}")
    return pontuacao


if __name__ == "__main__":
    print(get_name())
    print(get_instructions())
    print("Pontuação final:", play())