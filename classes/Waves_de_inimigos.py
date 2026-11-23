from inimigo import Goblin, Monstro_Sombrio, Chefe_Da_Fase, Merlin


class Waves_de_Inimigos():
    def __init__(self):
        self.numero_da_fase = 0
        self.terminou_rodada = False

    def rodada(self):
        self.numero_da_fase+=1

dicionario_traducao = {'Goblin': Goblin, 'Monstro_Sombrio': Monstro_Sombrio, 'Chefe_Da_Fase': Chefe_Da_Fase, 'Merlin': Merlin}


Fases = {1:[{'tipo': 'Goblin', 'quantidade': 3, 'intervalo_de_tempo': 1.0}],
         2: [{'tipo': 'Monstro_Sombrio', 'quantidade': 3, 'intervalo_de_tempo': 1.0}],
         3: [{'tipo': 'Monstro_Sombrio', 'quantidade': 2, 'intervalo_de_tempo':0.5}, {'tipo':'Goblin', 'quantidade':2,'intervalo_de_tempo': 0.5}],
         4: [{'tipo': 'Goblin', 'quantidade': 5, 'intervalo_de_tempo': 0.3},{'tipo': 'Monstro_Sombrio', 'quantidade': 5, 'intervalo_de_tempo': 1.5}],
         5:[{'tipo': 'Goblin', 'quantidade': 15, 'intervalo_de_tempo': 1.0}, {'tipo': 'Monstro_Sombrio', 'quantidade': 10, 'intervalo_de_tempo': 0.5}],
         6: [{'tipo': 'Goblin', 'quantidade': 10, 'intervalo_de_tempo': 1.0}, {'tipo': 'Chefe_Da_Fase', 'quantidade': 1, 'intervalo_de_tempo': 1.0}],
         7: [{'tipo': 'Goblin', 'quantidade': 8, 'intervalo_de_tempo': 0.7},{'tipo': 'Monstro_Sombrio', 'quantidade': 3, 'intervalo_de_tempo': 1.5}],
         8: [{'tipo': 'Monstro_Sombrio', 'quantidade': 6, 'intervalo_de_tempo': 1.0}, {'tipo': 'Goblin', 'quantidade': 10, 'intervalo_de_tempo': 0.5}, {'tipo': 'Chefe_Da_Fase', 'quantidade': 1, 'intervalo_de_tempo': 1.0}],
         9: [{'tipo': 'Goblin', 'quantidade': 12, 'intervalo_de_tempo': 0.4},{'tipo': 'Monstro_Sombrio', 'quantidade': 8, 'intervalo_de_tempo': 0.8},],
         10: [{'tipo': 'Goblin', 'quantidade': 15, 'intervalo_de_tempo': 0.3},{'tipo': 'Monstro_Sombrio', 'quantidade': 10, 'intervalo_de_tempo': 0.6},{'tipo': 'Merlin', 'quantidade': 1, 'intervalo_de_tempo': 3.0}]}
