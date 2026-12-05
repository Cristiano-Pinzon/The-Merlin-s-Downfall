import pygame

class Inimigo():
    def __init__(self,waypoints,vida,velocidade,recompensa,forca):
        self.posicao = pygame.Vector2(waypoints[0]) #posicao inicial, essa funcao do pygame pega a tupla da posição e insere no jogo
        self.forca = forca
        self.vida_maxima = vida
        self.vida_atual = vida
        self.velocidade = velocidade
        self.recompensa = recompensa
        self.waypoints = waypoints
        self.fim = False
        self.indice_alvos = 1
        self.tempo_congelado = 0
        self.direcao = "south"
    
    def mudar_posicao_inimigo(self, tempo_por_frame):
        if self.fim == True:
            return True # Chegou no final da fase
        if self.tempo_congelado > 0:
            self.tempo_congelado -= tempo_por_frame
            return
        alvos = pygame.Vector2(self.waypoints[self.indice_alvos]) #posicao dos alvos na lista de waypoints
        direcao = alvos - self.posicao # o quanto vao andar da posicao atual ate a nova
        quanto_falta = direcao.length()#quanto falta para acabar o waypoint, é usado para 
        passo = self.velocidade * tempo_por_frame #quanto pode andar nesse frame

        if quanto_falta > 0:
            if abs(direcao.x) > abs(direcao.y):
                self.direcao = "east" if direcao.x > 0 else "west"
            else:
                self.direcao = "south" if direcao.y > 0 else "north"

        if quanto_falta <= passo:
            self.posicao = alvos # iguala para nao haver o risco de ter passado
            self.indice_alvos+=1 # passa de waypoint
            if self.indice_alvos >= len(self.waypoints):
                self.fim = True #acabou a fase

        else:
            self.posicao += direcao.normalize() * passo # anda na direcao dos alvos que seriam os waypoints



        if self.indice_alvos > len(self.waypoints):# se o indice atual do alvo passar da lista de posicoes do mapa mostra q ele chegou no final
            self.fim = True

    def esta_vivo(self): # checa se ta vivo
        if self.vida_atual > 0:
            return True
        else:
            return False


    def congelar(self, tempo):
        self.tempo_congelado = tempo
        
class Goblin(Inimigo): # RAPIDO E FRACO
    def __init__(self, waypoints):
        super().__init__(waypoints,50,100,20,25) # VALORES DE REFERENCIA PARA AS OUTRAS SUBCLASSES, PROVAVELMENTE SERAO ALTERADOS

    def dano_recebido_pelo_inimigo(self,dano_heroi): # Criar o dano de cada heroi e ir alterando
        self.vida_atual = max(0,self.vida_atual - dano_heroi)

    def dano_causado_pelo_inimigo(self,vida_jogador): # Se os herois nao conseguirem matar ele; Vida jogador = vida restante do player na partida 
        vida_atual_jogador = vida_jogador - self.forca  
        return vida_atual_jogador
        

class Monstro_Sombrio(Inimigo): # LENTO E FORTE (RECOMPENSA MAIOR QUE A DO GOBLIN)
    def __init__(self, waypoints):
        super().__init__(waypoints,100,50,45,50) # vida 100 (o dobro do Goblin), porque e lento e forte

    def dano_recebido_pelo_inimigo(self,dano_heroi): # Criar o dano de cada heroi e ir alterando
        self.vida_atual = max(0,self.vida_atual - dano_heroi)# chega ate 0 no maximo

    def dano_causado_pelo_inimigo(self,vida_jogador):  
        vida_atual_jogador = vida_jogador - self.forca  
        return vida_atual_jogador

class Chefe_Da_Fase(Inimigo): # RAPIDO E FORTE (RECOMPENSA ALTA):
    def __init__(self, waypoints):
        super().__init__(waypoints, 250,100, 250,50) # forca 50: chegar na torre tira metade da vida, nao derrota imediata

    def dano_recebido_pelo_inimigo(self,dano_heroi): # Criar o dano de cada heroi e ir alterando
        self.vida_atual = max(0,self.vida_atual - dano_heroi)

    def dano_causado_pelo_inimigo(self,vida_jogador): 
        vida_atual_jogador = vida_jogador - self.forca  
        return vida_atual_jogador
        

class Merlin(Inimigo):
    def __init__(self, waypoints):
        super().__init__(waypoints, 800, 25, 400, 200)


    def dano_recebido_pelo_inimigo(self,dano_heroi): # Criar o dano de cada heroi e ir alterando
            self.vida_atual = max(0,self.vida_atual - dano_heroi)
    
    def dano_causado_pelo_inimigo(self,vida_jogador): 
        vida_atual_jogador = vida_jogador - self.forca  
        return vida_atual_jogador