import random
import os

JOGADOR = "X"
COMPUTADOR = "O"
VAZIO = " "

# Probabilidade de o computador jogar numa posição aleatória.
PROB_ERRO = 0.25

# Combinações de posições (0 a 8) que dão vitória: linhas, colunas e diagonais
LINHAS_VENCEDORAS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # linhas
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # colunas
    (0, 4, 8), (2, 4, 6),              # diagonais
]

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def get_name():
    return "Jogo do Galo"


def get_instructions():
    return (
        "OBJETIVO: fazer uma linha de 3 símbolos iguais (horizontal, vertical "
        "ou diagonal) antes do computador.\n"
        f"REGRAS: tu jogas com {JOGADOR} e começas; o computador joga com {COMPUTADOR}. "
        "Cada jogador marca uma posição livre por turno.\n"
        "INTERAÇÃO: escolhe a posição (1 a 9) indicada no tabuleiro.\n"
        "VITÓRIA: 3 em linha. DERROTA: o computador faz 3 em linha. "
        "EMPATE: o tabuleiro enche sem vencedor.\n"
        "PONTUAÇÃO: vitória = 100 pontos menos 10 por cada jogada além das 3 "
        "mínimas; empate = 50 pontos; derrota = 0 pontos."
    )


def mostrar_tabuleiro(tabuleiro):
    """Desenha o tabuleiro. As posições livres mostram o seu número (1 a 9)."""
    celulas = [c if c != VAZIO else str(i + 1) for i, c in enumerate(tabuleiro)]
    print()
    for linha in range(3):
        a, b, c = celulas[linha * 3: linha * 3 + 3]
        print(f" {a} | {b} | {c} ")
        if linha < 2:
            print("---+---+---")
    print()


def ler_jogada(tabuleiro):
    """Pede uma posição ao jogador e só devolve quando for válida e livre."""
    while True:
        try:
            posicao = int(input("A tua jogada (1-9): "))
        except ValueError:
            print("Entrada inválida, introduza um número.")
            continue
        if not 1 <= posicao <= 9:
            print("Introduza um valor entre 1 e 9.")
        elif tabuleiro[posicao - 1] != VAZIO:
            print("Essa posição já está ocupada.")
        else:
            return posicao - 1  # a lista começa em 0


def vencedor(tabuleiro):
    """Devolve o símbolo do vencedor ('X' ou 'O') ou None se ainda não há."""
    for a, b, c in LINHAS_VENCEDORAS:
        if tabuleiro[a] != VAZIO and tabuleiro[a] == tabuleiro[b] == tabuleiro[c]:
            return tabuleiro[a]
    return None


def posicoes_livres(tabuleiro):
    """Devolve a lista de posições (0 a 8) que ainda estão livres."""
    return [i for i, c in enumerate(tabuleiro) if c == VAZIO]


def jogada_computador(tabuleiro):
    """Escolhe a posição do computador: ganhar, bloquear, centro, cantos, resto."""
    livres = posicoes_livres(tabuleiro)

    # De vez em quando joga ao acaso, para ser possível ganhar-lhe
    if random.random() < PROB_ERRO:
        return random.choice(livres)

    # 1º tenta ganhar; 2º tenta bloquear o jogador
    for simbolo in (COMPUTADOR, JOGADOR):
        for pos in livres:
            tabuleiro[pos] = simbolo          # experimenta a jogada...
            ganha = vencedor(tabuleiro) == simbolo
            tabuleiro[pos] = VAZIO            # ...e desfaz
            if ganha:
                return pos

    if 4 in livres:
        return 4
    cantos = [p for p in (0, 2, 6, 8) if p in livres]
    if cantos:
        return random.choice(cantos)
    return random.choice(livres)


def calcular_pontuacao(resultado, jogadas):
    """Vitória: 100 - 10 por jogada além das 3 mínimas. Empate: 50. Derrota: 0."""
    if resultado == "vitoria":
        return 100 - (jogadas - 3) * 10
    if resultado == "empate":
        return 50
    return 0


def play():
    """Corre uma partida completa e devolve a pontuação obtida."""
    tabuleiro = [VAZIO] * 9
    jogadas = 0

    print(f"\nTu és o {JOGADOR} e começas.")

    while True:
        # Vez do jogador
        mostrar_tabuleiro(tabuleiro)
        tabuleiro[ler_jogada(tabuleiro)] = JOGADOR
        limpar()
        jogadas += 1

        if vencedor(tabuleiro) == JOGADOR:
            resultado = "vitoria"
            break
        if not posicoes_livres(tabuleiro):
            resultado = "empate"
            break

        # Vez do computador
        pos = jogada_computador(tabuleiro)
        tabuleiro[pos] = COMPUTADOR
        print(f"\nO computador jogou na posição {pos + 1}.")

        if vencedor(tabuleiro) == COMPUTADOR:
            resultado = "derrota"
            break

    mostrar_tabuleiro(tabuleiro)
    if resultado == "vitoria":
        print("Ganhaste!")
    elif resultado == "empate":
        print("Empate.")
    else:
        print("O computador ganhou.")

    pontuacao = calcular_pontuacao(resultado, jogadas)
    print(f"Pontuação: {pontuacao}")
    return pontuacao


if __name__ == "__main__":
    print(get_name())
    print(get_instructions())
    print("Pontuação final:", play())