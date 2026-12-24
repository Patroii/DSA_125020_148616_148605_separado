from datetime import datetime

FORMATO_DATA = "%Y-%m-%d %H:%M:%S"


def agora():
    """Devolve a data e hora atuais como texto (ex.: '2026-12-23 18:30:00')."""
    return datetime.now().strftime(FORMATO_DATA)


class Jogador:
    """Representa um jogador registado no Arcade."""

    def __init__(self, username, nome=None, data_criacao=None, ultima_utilizacao=None):
        # Nome de utilizador: identificador único, não muda.
        self.__username = username
        # Nome de apresentação: se não for indicado, usa o username.
        self.__nome = nome if nome else username
        # Datas guardadas como texto, para ser fácil escrever e ler do CSV.
        self.__data_criacao = data_criacao if data_criacao else agora()
        self.__ultima_utilizacao = ultima_utilizacao if ultima_utilizacao else self.__data_criacao

    # ---------- Getters ----------
    def get_username(self):
        return self.__username

    def get_nome(self):
        return self.__nome

    def get_data_criacao(self):
        return self.__data_criacao

    def get_ultima_utilizacao(self):
        return self.__ultima_utilizacao

    # ---------- Setters ----------
    def set_nome(self, novo_nome):
        """Altera o nome de apresentação. Devolve True se foi aceite."""
        novo_nome = novo_nome.strip()
        if not novo_nome:
            return False
        self.__nome = novo_nome
        return True

    def atualizar_utilizacao(self):
        """Regista a data e hora atuais como última utilização."""
        self.__ultima_utilizacao = agora()

    # ---------- Persistência (CSV) ----------
    def para_linha(self):
        """Devolve os dados do jogador como lista, pronta a escrever no CSV."""
        return [self.__username, self.__nome, self.__data_criacao, self.__ultima_utilizacao]

    # ---------- Texto ----------
    def __str__(self):
        return f"{self.__nome} (@{self.__username})"


if __name__ == "__main__":
    # Teste rápido: só corre se executares este ficheiro diretamente.
    j = Jogador("ana123")
    print(j)
    j.set_nome("Ana")
    j.atualizar_utilizacao()
    print(j)
    print(j.para_linha())
    # Recriar a partir de uma linha do CSV:
    j2 = Jogador(*j.para_linha())
    print(j2.get_nome(), j2.get_data_criacao())