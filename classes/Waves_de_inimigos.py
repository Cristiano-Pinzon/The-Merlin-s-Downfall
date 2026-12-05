from classes.Classe_inimigo import Goblin, Monstro_Sombrio, Chefe_Da_Fase, Merlin



dicionario_traducao = {'Goblin': Goblin, 'Monstro_Sombrio': Monstro_Sombrio, 'Chefe_Da_Fase': Chefe_Da_Fase, 'Merlin': Merlin}


Fases = {1:[{'tipo': 'Goblin', 'quantidade': 3, 'intervalo_de_tempo': 1.0}],
         2: [{'tipo': 'Monstro_Sombrio', 'quantidade': 3, 'intervalo_de_tempo': 1.0}],
         3: [{'tipo': 'Monstro_Sombrio', 'quantidade': 2, 'intervalo_de_tempo':0.5}, {'tipo':'Goblin', 'quantidade':2,'intervalo_de_tempo': 0.5}],
         4: [{'tipo': 'Goblin', 'quantidade': 5, 'intervalo_de_tempo': 0.3},{'tipo': 'Monstro_Sombrio', 'quantidade': 5, 'intervalo_de_tempo': 1.5}],
         5:[{'tipo': 'Goblin', 'quantidade': 10, 'intervalo_de_tempo': 1.0}, {'tipo': 'Monstro_Sombrio', 'quantidade': 5, 'intervalo_de_tempo': 1.0}],
         6: [{'tipo': 'Goblin', 'quantidade': 12, 'intervalo_de_tempo': 1.0}, {'tipo': 'Monstro_Sombrio', 'quantidade': 3, 'intervalo_de_tempo': 1.0}, {'tipo': 'Chefe_Da_Fase', 'quantidade': 1, 'intervalo_de_tempo': 1.0}],
         7: [{'tipo': 'Goblin', 'quantidade': 10, 'intervalo_de_tempo': 0.7},{'tipo': 'Monstro_Sombrio', 'quantidade': 7, 'intervalo_de_tempo': 1.5}],
         8: [{'tipo': 'Monstro_Sombrio', 'quantidade': 6, 'intervalo_de_tempo': 1.0}, {'tipo': 'Goblin', 'quantidade': 10, 'intervalo_de_tempo': 0.5}, {'tipo': 'Chefe_Da_Fase', 'quantidade': 1, 'intervalo_de_tempo': 1.0}],
         9: [{'tipo': 'Goblin', 'quantidade': 12, 'intervalo_de_tempo': 0.4},{'tipo': 'Monstro_Sombrio', 'quantidade': 8, 'intervalo_de_tempo': 0.8},],
         10: [{'tipo': 'Goblin', 'quantidade': 15, 'intervalo_de_tempo': 0.3},{'tipo': 'Monstro_Sombrio', 'quantidade': 10, 'intervalo_de_tempo': 0.6},{'tipo': 'Merlin', 'quantidade': 1, 'intervalo_de_tempo': 3.0}]}


class Waves_de_Inimigos():
    def __init__(self,waypoints):
        self.waypoints = waypoints
        self.numero_da_fase = 0
        self.terminou_rodada = False
        self.cronometro = 0.0
        self.terminou_partida = False
        self.grupo_de_inimigos_rodada = []

    def rodada(self):
        nova_lista = []
        self.numero_da_fase+=1
        for i in Fases[self.numero_da_fase]:
            nova_lista.append(i.copy())
        self.grupo_de_inimigos_rodada = nova_lista #Lista com inimigos da rodada
        self.cronometro = self.grupo_de_inimigos_rodada[0]['intervalo_de_tempo'] # Pega cada inimigo e utiliza o intervalo de tempo dele no clock
        self.terminou_rodada = False 
        
        if self.grupo_de_inimigos_rodada == []:
            self.terminou_rodada = True # Acabou a rodada

    def surgimento_inimigos(self,tempo):
        if self.terminou_rodada == True or self.grupo_de_inimigos_rodada == []:
            return False # nada para nascer

        grupo = self.grupo_de_inimigos_rodada[0] # grupo que esta na vez de nascer
        self.cronometro += tempo
        if self.cronometro < grupo['intervalo_de_tempo']:
            return False # ainda nao deu o tempo do inimigo nascer

        self.cronometro = 0.0
        inimigo = dicionario_traducao[grupo['tipo']](self.waypoints) # cria um inimigo NOVO
        grupo['quantidade'] -= 1

        if grupo['quantidade'] <= 0: # acabou este grupo
            self.grupo_de_inimigos_rodada.pop(0) # tira o grupo da fila
            if  self.grupo_de_inimigos_rodada == []:
                self.terminou_rodada = True # acabou a rodada: nao ha mais grupos

        return inimigo
    def fase_concluida(self,inimigos_vivos):
        rodada_concluida = self.terminou_rodada == True and len(inimigos_vivos) == 0 # se nao fizer isso a vitoria conta antes de derrotar o merlin
        if rodada_concluida == True and self.numero_da_fase >=10:
            self.terminou_partida = True
    
        return rodada_concluida # verifica derrota ou vitoria



