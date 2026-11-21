import pygame

class Inimigo():
    def __init__(self,waypoints,vida,velocidade,recompensa,forca):
        self.posicao = pygame.Vector2(waypoints[0]) #posicao inicial, essa funcao do pygame pega a tupla da posição e insere no jogo
        self.forca = forca
        self.vida = vida
        self.velocidade = velocidade
        self.recompensa = recompensa
        self.waypoints = waypoints
    #preciso que criem os waypoints para que eu implemente na classe

    def mudar_posicao_inimigo(self):#Nao sei fazer ainda, tenho q pesquisar
        for i in range(1,len(self.waypoints)-1):
            pygame.Vector2(self.waypoints[i])

class Goblin(Inimigo): # RAPIDO E FRACO (RECOMPENSA IGUAL A DO MONSTRO SOMBRIO)
    def __init__(self, waypoints):
        super().__init__(waypoints,50,100,50,25) # VALORES DE REFERENCIA PARA AS OUTRAS SUBCLASSES, PROVAVELMENTE SERAO ALTERADOS

    def dano_recebido_pelo_inimigo(self,dano_heroi): # Criar o dano de cada heroi e ir alterando
        self.vida -= dano_heroi

    def dano_causado_pelo_inimigo(self,vida_jogador): # Se os herois nao conseguirem matar ele; Vida jogador = vida restante do player na partida 
        vida_jogador -= self.forca

class Monstro_Sombrio(Inimigo): # LENTO E FORTE (RECOMPENSA IGUAL A DO GOBLIN)
    def __init__(self, waypoints):
        super().__init__(waypoints,50,50,50,50)

    def dano_recebido_pelo_inimigo(self,dano_heroi): # Criar o dano de cada heroi e ir alterando
        self.vida -= dano_heroi

    def dano_causado_pelo_inimigo(self,vida_jogador):    
        vida_jogador -= self.forca

class Chefe_Da_Fase(Inimigo): # RAPIDO E FORTE (RECOMPENSA ALTA):
    def __init__(self, waypoints):
        super().__init__(waypoints, 150,100, 500,100)

    def dano_recebido_pelo_inimigo(self,dano_heroi): # Criar o dano de cada heroi e ir alterando
        self.vida -= dano_heroi

    def dano_causado_pelo_inimigo(self,vida_jogador): 
        vida_jogador -= self.forca

class Merlin(Inimigo):
    def __init__(self, waypoints):
        super().__init__(waypoints, 300, 25, 1000, 200)


    def dano_recebido_pelo_inimigo(self,dano_heroi): # Criar o dano de cada heroi e ir alterando
            self.vida -= dano_heroi
    
    def dano_causado_pelo_inimigo(self,vida_jogador): 
        vida_jogador -= self.forca
