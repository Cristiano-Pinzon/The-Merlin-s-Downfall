from mapas import CENARIOS

#a ordem dos mapas é a do CENARIOS (vila, montanha, deserto)
ORDEM = list(CENARIOS)

#mapas que o jogador já zerou (fica na memória enquanto o jogo estiver aberto)
zerados = []


def desbloqueado(nome):
    #o primeiro mapa sempre está liberado, os outros só se o anterior foi zerado
    indice = ORDEM.index(nome)
    if indice == 0:
        return True
    return ORDEM[indice - 1] in zerados


def registrar_vitoria(nome):
    if nome not in zerados:
        zerados.append(nome)