import os
import csv
import json
import importlib

from jogador import Jogador, agora
from utils import limpar, pausa, ler_opcao, cabecalho

# Caminhos dos ficheiros de dados (pasta data/, ao lado da pasta src/)
CAMINHO_PARTIDAS = os.path.join(os.path.dirname(__file__), "..", "data", "partidas.csv")
CAMINHO_JOGADORES = os.path.join(os.path.dirname(__file__), "..", "data", "jogadores.csv")
CAMINHO_JOGOS = os.path.join(os.path.dirname(__file__), "..", "data", "jogos.json")


class Arcade:
    """Plataforma principal: gere jogadores, menus, jogos, histórico e rankings."""

    def __init__(self):
        self.jogadores = []          # lista de objetos Jogador
        self.jogador_ativo = None    # Jogador que está a jogar (None = ninguém)
        self.a_correr = True         # passa a False para terminar o programa
        self.carregar_jogadores()
        self.carregar_jogos()
        self.carregar_partidas()

    def executar(self):
        """Ciclo principal: mostra o menu certo até o utilizador sair."""
        while self.a_correr:
            if self.jogador_ativo is None:
                self.menu_jogador()
            else:
                self.menu_principal()

    # ------------------------------------------------------------------
    # Jogadores
    # ------------------------------------------------------------------
    def menu_jogador(self):
        """Menu inicial, mostrado enquanto não há jogador ativo."""
        limpar()
        cabecalho('ARCADE')
        print('1- Criar jogador\n2- Mudar de jogador\n0- Sair')
        match ler_opcao(2):
            case 1:
                self.criar_jogador()
            case 2:
                self.mudar_jogador()
            case 0:
                self.a_correr = False

    def criar_jogador(self):
        """Pede um nome de utilizador único, cria o jogador e guarda-o."""
        while True:
            nick = input('Nome de jogador: ').strip()
            if not nick:
                print('O valor não pode estar vazio.')
            # any() devolve True se algum jogador já tiver este nome (ignora maiúsculas)
            elif any(j.get_username().lower() == nick.lower() for j in self.jogadores):
                print('Esse jogador já existe, escolha outro')
            else:
                break
        jogador = Jogador(nick)
        self.jogadores.append(jogador)
        self.jogador_ativo = jogador
        self.guardar_jogadores()

    def mudar_jogador(self):
        """Mostra os jogadores registados e define o escolhido como ativo."""
        if not self.jogadores:
            print()
            print('Ainda não há jogadores.')
            pausa()
            return
        limpar()
        cabecalho('JOGADORES')
        for i, j in enumerate(self.jogadores, 1):
            print(f'{i}- {j}')
        print('0- Voltar')
        opcao = ler_opcao(len(self.jogadores))
        if opcao != 0:
            # O menu começa em 1 mas a lista começa em 0, por isso opcao - 1
            self.jogador_ativo = self.jogadores[opcao - 1]
            self.jogador_ativo.atualizar_utilizacao()
            self.guardar_jogadores()

    def menu_perfil(self):
        """Mostra os dados do jogador ativo e permite alterar o nome de apresentação."""
        while True:
            j = self.jogador_ativo
            limpar()
            cabecalho('PERFIL')
            print(f'Nome de utilizador:   {j.get_username()}')
            print(f'Nome de apresentação: {j.get_nome()}')
            print(f'Data de criação:      {j.get_data_criacao()}')
            print(f'Última utilização:    {j.get_ultima_utilizacao()}')
            print('\n1- Alterar nome de apresentação\n0- Voltar')
            match ler_opcao(1):
                case 1:
                    self.alterar_nome()
                case 0:
                    return

    def alterar_nome(self):
        """Altera o nome de apresentação do jogador ativo e guarda a alteração."""
        novo = input('Novo nome de apresentação: ')
        # set_nome devolve False se o nome for vazio
        if self.jogador_ativo.set_nome(novo):
            self.guardar_jogadores()
            print('Nome alterado.')
        else:
            print('O valor não pode estar vazio.')
        pausa()

    def menu_principal(self):
        """Menu mostrado quando há um jogador ativo."""
        limpar()
        cabecalho('ARCADE')
        print(f'Olá {self.jogador_ativo.get_nome()}')
        print('1- Jogar\n2- Histórico\n3- Estatísticas\n4- Rankings\n'
              '5- Gerir perfil\n6- Mudar de jogador\n0- Sair')
        match ler_opcao(6):
            case 1:
                self.menu_jogos()
            case 2:
                self.menu_historico()
            case 3:
                self.mostrar_estatisticas()
            case 4:
                self.menu_rankings()
            case 5:
                self.menu_perfil()
            case 6:
                # Sem jogador ativo, o executar() volta ao menu_jogador
                self.jogador_ativo = None
            case 0:
                self.a_correr = False

    def carregar_jogos(self):
        """Lê o catálogo (jogos.json) e importa os módulos dos jogos."""
        self.jogos = []
        try:
            with open(CAMINHO_JOGOS, "r", encoding="utf-8") as f:
                catalogo = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return  # sem catálogo (ou inválido): não há jogos disponíveis

        for entrada in catalogo:
            try:
                # Importa o módulo a partir do nome guardado no JSON
                modulo = importlib.import_module(entrada["modulo"])
            except (ImportError, KeyError):
                continue  # módulo em falta: ignora este jogo
            # Só aceita jogos que cumprem a interface comum
            if all(hasattr(modulo, f) for f in ("get_name", "get_instructions", "play")):
                entrada["obj"] = modulo
                self.jogos.append(entrada)

    def menu_jogos(self):
        """Lista os jogos do catálogo e inicia o escolhido."""
        while True:
            limpar()
            cabecalho('JOGOS')
            for i, jogo in enumerate(self.jogos, 1):
                print(f'{i}- {jogo["nome"]}')
            print('0- Voltar')
            opcao = ler_opcao(len(self.jogos))
            if opcao == 0:
                return
            self.jogar(self.jogos[opcao - 1])

    def jogar(self, jogo):
        """Menu de um jogo: ver instruções ou jogar."""
        modulo = jogo["obj"]
        while True:
            limpar()
            cabecalho(modulo.get_name())
            print(jogo["descricao"])
            print('\n1- Ver instruções\n2- Jogar\n0- Voltar')
            match ler_opcao(2):
                case 1:
                    print()
                    print(modulo.get_instructions())
                    pausa()
                case 2:
                    self.partidas_seguidas(jogo)
                case 0:
                    return

    def partidas_seguidas(self, jogo):
        """Joga uma partida, regista-a e pergunta se quer jogar outra vez."""
        modulo = jogo["obj"]
        while True:
            limpar()
            pontuacao = modulo.play()   # o jogo trata de tudo e devolve a pontuação
            self.registar_partida(jogo["id"], pontuacao)
            print('\n1- Jogar novamente\n0- Voltar')
            if ler_opcao(1) == 0:
                return

    def carregar_jogadores(self):
        """Lê os jogadores do CSV. Se o ficheiro não existir, começa vazio."""
        try:
            with open(CAMINHO_JOGADORES, "r", encoding="utf-8", newline="") as f:
                for linha in csv.reader(f):
                    if len(linha) == 4:
                        # *linha separa a lista em argumentos para o __init__
                        self.jogadores.append(Jogador(*linha))
        except FileNotFoundError:
            pass  # primeira execução: ainda não há ficheiro

    def guardar_jogadores(self):
        """Reescreve o CSV com todos os jogadores."""
        os.makedirs(os.path.dirname(CAMINHO_JOGADORES), exist_ok=True)
        with open(CAMINHO_JOGADORES, "w", encoding="utf-8", newline="") as f:
            escritor = csv.writer(f)
            for j in self.jogadores:
                escritor.writerow(j.para_linha())

    def carregar_partidas(self):
        """Lê as partidas do CSV. Cada partida é [jogo_id, username, data, pontuacao]."""
        self.partidas = []
        try:
            with open(CAMINHO_PARTIDAS, "r", encoding="utf-8", newline="") as f:
                for linha in csv.reader(f):
                    if len(linha) == 4:
                        try:
                            linha[3] = int(linha[3])   # no CSV tudo é texto
                        except ValueError:
                            continue                   # linha corrompida: ignora
                        self.partidas.append(linha)
        except FileNotFoundError:
            pass  # primeira execução: ainda não há partidas

    def registar_partida(self, jogo_id, pontuacao):
        """Guarda a partida na lista e acrescenta uma linha ao CSV."""
        partida = [jogo_id, self.jogador_ativo.get_username(), agora(), pontuacao]
        self.partidas.append(partida)
        os.makedirs(os.path.dirname(CAMINHO_PARTIDAS), exist_ok=True)
        # "a" = acrescentar no fim, sem apagar o que já existe (append)
        with open(CAMINHO_PARTIDAS, "a", encoding="utf-8", newline="") as f:
            csv.writer(f).writerow(partida)

    def nome_jogo(self, id_jogo):
        """Devolve o nome do jogo a partir do id (ou o próprio id se não existir)."""
        for jogo in self.jogos:
            if jogo["id"] == id_jogo:
                return jogo["nome"]
        return id_jogo

    def nome_jogador(self, username):
        """Devolve o nome de apresentação a partir do username."""
        for j in self.jogadores:
            if j.get_username() == username:
                return j.get_nome()
        return username

    def escolher_jogo(self):
        """Mostra a lista de jogos e devolve o escolhido (None se voltar)."""
        limpar()
        cabecalho('ESCOLHER JOGO')
        for i, jogo in enumerate(self.jogos, 1):
            print(f'{i}- {jogo["nome"]}')
        print('0- Voltar')
        opcao = ler_opcao(len(self.jogos))
        if opcao == 0:
            return None
        return self.jogos[opcao - 1]

    def menu_historico(self):
        """Menu do histórico: todas as partidas ou filtrar por jogo."""
        while True:
            limpar()
            cabecalho('HISTÓRICO')
            print('1- Todas as partidas\n2- Filtrar por jogo\n0- Voltar')
            match ler_opcao(2):
                case 1:
                    self.mostrar_historico()
                case 2:
                    jogo = self.escolher_jogo()
                    if jogo is not None:
                        self.mostrar_historico(jogo)
                case 0:
                    return

    def mostrar_historico(self, jogo=None):
        """Mostra as partidas do jogador ativo, das mais recentes para as mais antigas."""
        username = self.jogador_ativo.get_username()
        # Só as partidas do jogador ativo (e do jogo escolhido, se houver filtro)
        minhas = [p for p in self.partidas
                  if p[1] == username and (jogo is None or p[0] == jogo["id"])]
        # A data é texto no formato AAAA-MM-DD HH:MM:SS, por isso ordena-se bem
        minhas.sort(key=lambda p: p[2], reverse=True)

        limpar()
        cabecalho('HISTÓRICO')
        if jogo is not None:
            print(f'Jogo: {jogo["nome"]}\n')
        if not minhas:
            print('Ainda não há partidas registadas.')
        else:
            print(f'{"Jogo":<25}{"Jogador":<15}{"Data":<21}{"Pontos":>6}')
            print('-' * 67)
            for id_jogo, user, data, pontuacao in minhas:
                print(f'{self.nome_jogo(id_jogo):<25}{user:<15}{data:<21}{pontuacao:>6}')
        pausa()

    def mostrar_estatisticas(self):
        """Mostra, por jogo, o nº de partidas, a melhor pontuação e a média."""
        username = self.jogador_ativo.get_username()
        minhas = [p for p in self.partidas if p[1] == username]

        limpar()
        cabecalho('ESTATÍSTICAS')
        if not minhas:
            print('Ainda não há partidas registadas.')
            pausa()
            return

        print(f'Partidas jogadas: {len(minhas)}\n')
        print(f'{"Jogo":<25}{"Partidas":>9}{"Melhor":>8}{"Média":>8}')
        print('-' * 50)
        for jogo in self.jogos:
            pontos = [p[3] for p in minhas if p[0] == jogo["id"]]
            if pontos:
                media = sum(pontos) / len(pontos)
                print(f'{jogo["nome"]:<25}{len(pontos):>9}{max(pontos):>8}{media:>8.1f}')
        pausa()

    def menu_rankings(self):
        """Menu dos rankings: todos os jogos ou filtrar por jogo."""
        while True:
            limpar()
            cabecalho('RANKINGS')
            print('1- Todos os jogadores\n2- Filtrar por jogo\n0- Voltar')
            match ler_opcao(2):
                case 1:
                    self.mostrar_ranking()
                case 2:
                    jogo = self.escolher_jogo()
                    if jogo is not None:
                        self.mostrar_ranking(jogo)
                case 0:
                    return

    def calcular_ranking(self, jogo=None):
        """Devolve [(username, melhor pontuação)] ordenada do melhor para o pior."""
        melhores = {}   # dicionário: username -> melhor pontuação
        for id_jogo, username, data, pontuacao in self.partidas:
            if jogo is not None and id_jogo != jogo["id"]:
                continue   # ignora partidas de outros jogos
            if username not in melhores or pontuacao > melhores[username]:
                melhores[username] = pontuacao
        return sorted(melhores.items(), key=lambda par: par[1], reverse=True)

    def mostrar_ranking(self, jogo=None):
        """Mostra o top 10 de jogadores (por melhor pontuação)."""
        ranking = self.calcular_ranking(jogo)

        limpar()
        cabecalho('RANKING')
        print(f'Jogo: {jogo["nome"] if jogo else "Todos os jogos"}\n')
        if not ranking:
            print('Ainda não há partidas registadas.')
        else:
            print(f'{"Pos":<5}{"Jogador":<20}{"Melhor":>8}')
            print('-' * 33)
            for pos, (username, pontuacao) in enumerate(ranking[:10], 1):
                print(f'{pos:<5}{self.nome_jogador(username):<20}{pontuacao:>8}')
        pausa()