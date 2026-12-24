import random
import os

MINIMO = 1
MAXIMO = 100

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def get_name():
    return "Adivinha o Número"


def get_instructions():
    return (
        "OBJETIVO: descobrir o número secreto que o computador escolheu.\n"
        f"REGRAS: o número está entre {MINIMO} e {MAXIMO}. "
        "Depois de cada tentativa, o jogo diz se o número secreto é maior ou menor.\n"
        "INTERAÇÃO: escreve um número inteiro e carrega em ENTER.\n"
        "VITÓRIA: o jogo termina quando acertares no número.\n"
        "PONTUAÇÃO: começas com 100 pontos e perdes 10 por cada tentativa "
        "depois da primeira (mínimo de 10 pontos se acertares)."
    )


def ler_tentativa():
    while True:
        try:
            tentativa = int(input("A tua tentativa: "))
        except ValueError:
            print("Entrada inválida, introduza um número inteiro.")
            continue
        if MINIMO <= tentativa <= MAXIMO:
            return tentativa
        print(f"O número tem de estar entre {MINIMO} e {MAXIMO}.")


def calcular_pontuacao(tentativas):
    """Menos tentativas = mais pontos. Nunca desce abaixo de 10."""
    return max(10, 100 - (tentativas - 1) * 10)


def play():
    maior = MAXIMO
    menor = MINIMO
    secreto = random.randint(MINIMO, MAXIMO)
    tentativas = 0

    print(f"\nPensei num número entre {MINIMO} e {MAXIMO}. Consegues adivinhar?\n")

    while True:
        tentativa = ler_tentativa()
        tentativas += 1  

        if tentativa < secreto:
            limpar()
            print("O número secreto é MAIOR.\n")
            if tentativa > menor:
                menor = tentativa
        elif tentativa > secreto:
            limpar()
            print("O número secreto é MENOR.\n")
            if tentativa < maior:
                maior = tentativa
        else:
            break
        print(f"Intervalo: [ {menor}  <  ?  <  {maior} ]")

    pontuacao = calcular_pontuacao(tentativas)
    print(f"\nAcertaste! O número era {secreto}.")
    print(f"Tentativas: {tentativas}")
    print(f"Pontuação: {pontuacao}")
    return pontuacao


if __name__ == "__main__":
    print(get_name())
    print(get_instructions())
    print("Pontuação final:", play())