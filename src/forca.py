import os
import random

CAMINHO_PALAVRAS = os.path.join(os.path.dirname(__file__), "..", "data", "words.txt")

MAX_ERROS = 6

PALAVRAS_POR_DEFEITO = ["python", "teclado", "ciclo", "lista", "funcao"]

# Desenho da forca para 0, 1, 2, ... 6 erros
DESENHOS = [
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def get_name():
    return "Jogo da Forca"


def get_instructions():
    return (
        "OBJETIVO: descobrir a palavra escondida, letra a letra.\n"
        f"REGRAS: podes errar no máximo {MAX_ERROS} vezes. "
        "As letras certas aparecem nas posições corretas; "
        "as erradas desenham a forca. Letras repetidas não contam como erro.\n"
        "INTERAÇÃO: escreve uma letra (sem acentos) e carrega em ENTER.\n"
        "VITÓRIA: descobrir todas as letras. DERROTA: atingir o máximo de erros.\n"
        "PONTUAÇÃO: se ganhares, 100 pontos menos 15 por cada erro (mínimo 10). "
        "Se perderes, 0 pontos."
    )


def carregar_palavras():
    palavras = []
    try:
        with open(CAMINHO_PALAVRAS, "r", encoding="utf-8") as f:
            for linha in f:
                palavra = linha.strip().lower()
                if palavra.isalpha():  # ignora linhas vazias ou com símbolos
                    palavras.append(palavra)
    except FileNotFoundError:
        pass
    if not palavras:
        print("(Ficheiro de palavras não encontrado, a usar palavras por defeito.)")
        palavras = PALAVRAS_POR_DEFEITO
    return palavras


def mostrar_estado(palavra, certas):
    return " ".join(letra if letra in certas else "_" for letra in palavra)


def ler_letra(usadas):
    while True:
        letra = input("Letra: ").strip().lower()
        if len(letra) != 1 or not letra.isalpha():
            print("Entrada inválida, introduza apenas uma letra.")
        elif letra in usadas:
            print("Já usaste essa letra, tenta outra.")
        else:
            return letra


def calcular_pontuacao(erros, ganhou):
    """Vitória: 100 - 15 por erro (mínimo 10). Derrota: 0."""
    if not ganhou:
        return 0
    return max(10, 100 - erros * 15)


def play():
    palavra = random.choice(carregar_palavras())
    certas = set()    
    usadas = set()    
    erros = 0

    print("\nVamos jogar à forca!")

    while True:
        print(DESENHOS[erros])
        print("\n" + mostrar_estado(palavra, certas))
        print(f"Letras usadas: {' '.join(sorted(usadas)) if usadas else '-'}")
        print(f"Erros: {erros}/{MAX_ERROS}\n")

        letra = ler_letra(usadas)
        usadas.add(letra)

        limpar()
        if letra in palavra:
            certas.add(letra)
            print("Boa, essa letra existe!")
        else:
            erros += 1
            print("Essa letra não existe.")

        if set(palavra) <= certas:
            ganhou = True
            break
        if erros == MAX_ERROS:
            ganhou = False
            break

    print(DESENHOS[erros])
    if ganhou:
        print(f"\nParabéns, descobriste a palavra: {palavra}")
    else:
        print(f"\nPerdeste! A palavra era: {palavra}")

    pontuacao = calcular_pontuacao(erros, ganhou)
    print(f"Erros: {erros} | Pontuação: {pontuacao}")
    return pontuacao


if __name__ == "__main__":
    print(get_name())
    print(get_instructions())
    print("Pontuação final:", play())