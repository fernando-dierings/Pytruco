import random

from logica.baralho import (
    criar_baralho,
    embaralhar_baralho,
    distribuir_cartas,
)

from logica.jogador import Jogador

from logica.regras_truco import (
    comparar_cartas,
    forca_carta,
)

class PartidaDuplas:

    def __init__(self, nome_jogador="Você", nome_parceiro="Parceiro"):
        # Participantes da mesa.
        self.jogador = Jogador(nome_jogador)
        self.computador_esquerda = Jogador("Computador 1")
        self.parceiro = Jogador(nome_parceiro)
        self.computador_direita = Jogador("Computador 2")

        # Pontuação das duas duplas.
        self.pontos_dupla_jogador = 0
        self.pontos_dupla_computador = 0

        # Configurações da mão.
        self.valor_mao = 1
        self.rodada = 0
        self.resultados_rodadas = []

        # Controle de quem começa.
        self.quem_comeca_mao = "jogador"
        self.quem_comeca_rodada = "jogador"
        self.proximo_a_comecar_mao = "jogador"

        # Estado da partida.
        self.mao_encerrada = False
        self.partida_finalizada = False

        # Controle da sequência de jogadas.
        self.quem_comeca_rodada_atual = "jogador"
        self.indice_jogador_atual = 0
        self.cartas_jogadas_rodada = []

        # Baralho.
        self.baralho = []

        # Inicia a primeira mão automaticamente.
        self.nova_mao()

    def nova_mao(self):

        from logica.baralho import (
            criar_baralho,
            embaralhar_baralho,
            distribuir_cartas,
        )

        from logica.jogador import Jogador
        from logica.regras_truco import forca_carta

        class PartidaDuplas:

            def __init__(self, nome_jogador="Você", nome_parceiro="Parceiro"):
                # Participantes da mesa.
                self.jogador = Jogador(nome_jogador)
                self.computador_esquerda = Jogador("Computador 1")
                self.parceiro = Jogador(nome_parceiro)
                self.computador_direita = Jogador("Computador 2")

                # Pontuação das duas duplas.
                self.pontos_dupla_jogador = 0
                self.pontos_dupla_computador = 0

                # Configurações da mão.
                self.valor_mao = 1
                self.rodada = 0
                self.resultados_rodadas = []

                # Controle de quem começa.
                self.quem_comeca_mao = "jogador"
                self.quem_comeca_rodada = "jogador"
                self.proximo_a_comecar_mao = "jogador"

                # Estado da partida.
                self.mao_encerrada = False
                self.partida_finalizada = False

                # Controle das jogadas.
                self.quem_comeca_rodada_atual = "jogador"
                self.indice_jogador_atual = 0
                self.cartas_jogadas_rodada = []

                # Baralho.
                self.baralho = []

                # Inicia a primeira mão.
                self.nova_mao()

            def nova_mao(self):
                self.baralho = criar_baralho()
                embaralhar_baralho(self.baralho)

                # Distribui três cartas para cada participante.
                self.jogador.receber_cartas(
                    distribuir_cartas(self.baralho)
                )

                self.computador_esquerda.receber_cartas(
                    distribuir_cartas(self.baralho)
                )

                self.parceiro.receber_cartas(
                    distribuir_cartas(self.baralho)
                )

                self.computador_direita.receber_cartas(
                    distribuir_cartas(self.baralho)
                )

                # Reinicia o estado da mão.
                self.rodada = 0
                self.resultados_rodadas = []
                self.valor_mao = 1
                self.mao_encerrada = False

                # Define quem começa.
                self.quem_comeca_mao = self.proximo_a_comecar_mao
                self.quem_comeca_rodada = self.quem_comeca_mao
                self.quem_comeca_rodada_atual = self.quem_comeca_mao

                self.indice_jogador_atual = 0
                self.cartas_jogadas_rodada = []

                # Alterna quem começa a próxima mão.
                ordem = [
                    "jogador",
                    "computador_esquerda",
                    "parceiro",
                    "computador_direita",
                ]

                indice = ordem.index(self.proximo_a_comecar_mao)
                self.proximo_a_comecar_mao = ordem[(indice + 1) % 4]

            def obter_ordem_jogadores(self):
                ordem = [
                    "jogador",
                    "computador_esquerda",
                    "parceiro",
                    "computador_direita",
                ]

                indice = ordem.index(self.quem_comeca_rodada_atual)

                return ordem[indice:] + ordem[:indice]

            def jogar_carta(self, nome_jogador, indice_carta):
                if self.mao_encerrada:
                    return "A mão já terminou."

                ordem = self.obter_ordem_jogadores()

                if self.indice_jogador_atual >= 4:
                    return "A rodada já foi concluída."

                jogador_atual = ordem[self.indice_jogador_atual]

                if nome_jogador != jogador_atual:
                    return "Não é a vez deste jogador."

                participante = getattr(self, nome_jogador)

                carta = participante.jogar_carta(indice_carta)

                if carta is None:
                    return "Índice de carta inválido."

                self.cartas_jogadas_rodada.append({
                    "jogador": nome_jogador,
                    "carta": carta,
                })

                self.indice_jogador_atual += 1

                # Conclui automaticamente após a quarta carta.
                if len(self.cartas_jogadas_rodada) == 4:
                    resultado = self.concluir_rodada()

                    return {
                        "carta": carta,
                        "rodada_concluida": True,
                        "resultado": resultado,
                    }

                return {
                    "carta": carta,
                    "rodada_concluida": False,
                }

            def determinar_vencedor_rodada(self):
                if len(self.cartas_jogadas_rodada) != 4:
                    return None

                maior_forca = max(
                    forca_carta(jogada["carta"])
                    for jogada in self.cartas_jogadas_rodada
                )

                vencedores = [
                    jogada["jogador"]
                    for jogada in self.cartas_jogadas_rodada
                    if forca_carta(jogada["carta"]) == maior_forca
                ]

                dupla_jogador = any(
                    nome in ("jogador", "parceiro")
                    for nome in vencedores
                )

                dupla_computador = any(
                    nome in ("computador_esquerda", "computador_direita")
                    for nome in vencedores
                )

                if dupla_jogador and dupla_computador:
                    resultado = "empate"
                elif dupla_jogador:
                    resultado = "jogador"
                else:
                    resultado = "computador"

                return {
                    "resultado": resultado,
                    "vencedores": vencedores,
                }

            def concluir_rodada(self):
                resultado = self.determinar_vencedor_rodada()

                if resultado is None:
                    return None

                # Guarda quem iniciou a rodada.
                primeiro_jogador = self.quem_comeca_rodada_atual

                self.resultados_rodadas.append(resultado["resultado"])
                self.rodada += 1

                # Verifica se a mão terminou.
                vencedor_mao = self.determinar_vencedor_mao()

                if vencedor_mao is not None:
                    self.encerrar_mao(vencedor_mao)

                    return {
                        "resultado": resultado["resultado"],
                        "vencedor_mao": vencedor_mao,
                        "rodada": self.rodada,
                        "valor_mao": self.valor_mao,
                    }

                # Define quem começa a próxima rodada.
                if resultado["resultado"] == "jogador":
                    vencedores_dupla = [
                        nome for nome in resultado["vencedores"]
                        if nome in ("jogador", "parceiro")
                    ]

                    self.quem_comeca_rodada = (
                        primeiro_jogador
                        if primeiro_jogador in vencedores_dupla
                        else vencedores_dupla[0]
                    )

                elif resultado["resultado"] == "computador":
                    vencedores_dupla = [
                        nome for nome in resultado["vencedores"]
                        if nome in (
                            "computador_esquerda",
                            "computador_direita",
                        )
                    ]

                    self.quem_comeca_rodada = (
                        primeiro_jogador
                        if primeiro_jogador in vencedores_dupla
                        else vencedores_dupla[0]
                    )

                else:
                    self.quem_comeca_rodada = primeiro_jogador

                self.quem_comeca_rodada_atual = self.quem_comeca_rodada

                # Prepara a próxima rodada.
                self.indice_jogador_atual = 0
                self.cartas_jogadas_rodada = []

                return resultado

            def determinar_vencedor_mao(self):
                resultados = self.resultados_rodadas

                vitorias_jogador = resultados.count("jogador")
                vitorias_computador = resultados.count("computador")

                if vitorias_jogador >= 2:
                    return "jogador"

                if vitorias_computador >= 2:
                    return "computador"

                if len(resultados) < 3:
                    return None

                primeira, segunda, terceira = resultados

                # Primeira rodada empatada.
                if primeira == "empate":
                    if segunda != "empate":
                        return segunda
                    return terceira if terceira != "empate" else None

                # Segunda rodada empatada.
                if segunda == "empate":
                    return primeira

                # Rodadas divididas.
                return terceira if terceira != "empate" else None

            def encerrar_mao(self, vencedor=None):
                if self.mao_encerrada:
                    return None

                if vencedor is None:
                    vencedor = self.determinar_vencedor_mao()

                if vencedor is None:
                    return None

                if vencedor == "jogador":
                    self.pontos_dupla_jogador += self.valor_mao

                elif vencedor == "computador":
                    self.pontos_dupla_computador += self.valor_mao

                self.mao_encerrada = True

                return vencedor

            def partida_encerrada(self):
                return (
                        self.pontos_dupla_jogador >= 12
                        or self.pontos_dupla_computador >= 12
                )
