import random
import os

OPCOES = ["pedra", "papel", "tesoura"]

RELACOES = {
    "pedra": "tesoura",
    "tesoura": "papel",
    "papel": "pedra",
}

VITORIAS_PARA_GANHAR = 3

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def pausa():
    input("\nPrima ENTER para continuar...")


def get_name():
    return "Pedra, Papel ou Tesoura"


def get_instructions():
    return (
        "OBJETIVO: vencer o computador numa série de rondas.\n"
        "REGRAS: Pedra vence Tesoura, Tesoura vence Papel, Papel vence Pedra. "
        "Escolhas iguais dão empate e a ronda não conta.\n"
        "INTERAÇÃO: em cada ronda escolhe 1 (Pedra), 2 (Papel) ou 3 (Tesoura).\n"
        f"VITÓRIA: ganha quem chegar primeiro a {VITORIAS_PARA_GANHAR} vitórias.\n"
        "PONTUAÇÃO: +20 por cada ronda ganha, -10 por cada ronda perdida "
        "e +50 se ganhares a partida (mínimo de 0)."
    )


def ler_escolha():
    while True:
        try:
            numero = int(input("A tua escolha (1-Pedra, 2-Papel, 3-Tesoura): "))
        except ValueError:
            print("Entrada inválida, introduza um número.")
            continue
        if 1 <= numero <= len(OPCOES):
            return OPCOES[numero - 1]
        print(f"Introduza um valor entre 1 e {len(OPCOES)}.")


def resultado_ronda(jogador, computador):
    if jogador == computador:
        return "empate"
    if RELACOES[jogador] == computador:
        return "vitoria"
    return "derrota"


def calcular_pontuacao(vitorias, derrotas, ganhou):
    """+20 por vitória, -10 por derrota, +50 se ganhou a partida. Nunca negativa."""
    pontos = vitorias * 20 - derrotas * 10
    if ganhou:
        pontos += 50
    return max(0, pontos)


def play():
    vitorias = 0
    derrotas = 0
    ronda = 0

    print(f"\nPrimeiro a {VITORIAS_PARA_GANHAR} vitórias ganha!\n")

    while vitorias < VITORIAS_PARA_GANHAR and derrotas < VITORIAS_PARA_GANHAR:
        ronda += 1
        print(f"--- Ronda {ronda} ---")
        escolha_jogador = ler_escolha()
        escolha_computador = random.choice(OPCOES)

        print(f"Tu: {escolha_jogador} | Computador: {escolha_computador}")

        resultado = resultado_ronda(escolha_jogador, escolha_computador)
        if resultado == "vitoria":
            vitorias += 1
            print("Ganhaste a ronda!")
        elif resultado == "derrota":
            derrotas += 1
            print("Perdeste a ronda.")
        else:
            print("Empate.")
        pausa()
        limpar()

        print(f"Resultado: Tu {vitorias} - {derrotas} Computador\n")

    ganhou = vitorias == VITORIAS_PARA_GANHAR
    pontuacao = calcular_pontuacao(vitorias, derrotas, ganhou)

    if ganhou:
        print("Ganhaste a partida!")
    else:
        print("O computador ganhou a partida.")
    print(f"Pontuação: {pontuacao}")
    return pontuacao


if __name__ == "__main__":
    print(get_name())
    print(get_instructions())
    print("Pontuação final:", play())