import os
import pygame
from constants import *
from classes.Classe_projetil import Projetil
from classes.Classe_habilidades import Chuva_De_Flechas


class Heroi():
    def __init__(self, nome, titulo, posicao, pasta, velocidade, alcance, dano, tempo_recarga, nome_ult, tempo_ult):
        self.nome = nome
        self.titulo = titulo
        self.posicao = pygame.Vector2(posicao)
        self.velocidade = velocidade
        self.alcance = alcance
        self.dano = dano
        self.tempo_recarga = tempo_recarga
        self.cronometro = 0.0
        self.nome_ult = nome_ult
        self.tempo_ult = tempo_ult
        self.cronometro_ult = 0.0
        self.petrificado = True # todo mundo comeca de pedra
        self.alvo = None
        self.direcao = "south"

        # Controle da animacao de caminhada
        self.andando = False
        self.frame_atual = 0
        self.tempo_animacao = 0.0
        self.velocidade_animacao = 8.0 # frames por segundo

        self.imagens = {} # uma imagem parada pra cada direcao
        self.imagens_andando = {} # lista de frames andando pra cada direcao

        for direcao in ["south", "north", "east", "west"]:
            self.imagens[direcao] = pygame.image.load(pasta + "/" + direcao + ".png").convert_alpha()
            
            # Carrega a spritesheet de caminhada com 8 frames
            caminho_walking = f"{pasta}/walking/walking_{direcao}.png"
            if os.path.exists(caminho_walking):
                self.imagens_andando[direcao] = self._fatiar_spritesheet(caminho_walking, 8)
            else:
                self.imagens_andando[direcao] = [self.imagens[direcao]]

        self.imagem_normal = self.imagens["south"]
        self.imagem_pedra = pygame.transform.grayscale(self.imagem_normal)

    def _fatiar_spritesheet(self, caminho, num_frames, tamanho_destino=None):
        sheet = pygame.image.load(caminho).convert_alpha()
        largura_frame = sheet.get_width() // num_frames
        altura_frame = sheet.get_height()
        frames = []

        for i in range(num_frames):
            rect = pygame.Rect(i * largura_frame, 0, largura_frame, altura_frame)
            frame = sheet.subsurface(rect).copy()
            if tamanho_destino:
                frame = pygame.transform.scale(frame, tamanho_destino)
            frames.append(frame)

        return frames

    def mover(self, teclas, tempo_por_frame):
        movimento = pygame.Vector2(0, 0)
        if teclas[pygame.K_w] == True:
            movimento.y -= 1
            self.direcao = "north"
        if teclas[pygame.K_s] == True:
            movimento.y += 1
            self.direcao = "south"
        if teclas[pygame.K_a] == True:
            movimento.x -= 1
            self.direcao = "west"
        if teclas[pygame.K_d] == True:
            movimento.x += 1
            self.direcao = "east"

        if movimento.length() > 0:
            self.andando = True
            self.posicao += movimento.normalize() * self.velocidade * tempo_por_frame # normalize senao na diagonal anda mais rapido
            
            # Avanca o frame da animacao usando o tempo_por_frame (dt)
            self.tempo_animacao += self.velocidade_animacao * tempo_por_frame
            frames = self.imagens_andando[self.direcao]
            self.frame_atual = int(self.tempo_animacao) % len(frames)
        else:
            self.andando = False
            self.tempo_animacao = 0.0
            self.frame_atual = 0

    def encontrar_alvo(self, inimigos):
        self.alvo = None
        for inimigo in inimigos:
            if self.posicao.distance_to(inimigo.posicao) <= self.alcance:
                if self.alvo == None or inimigo.indice_alvos > self.alvo.indice_alvos: # mira no mais adiantado
                    self.alvo = inimigo

    def atacar(self, tempo_por_frame):
        self.cronometro -= tempo_por_frame
        self.cronometro_ult = max(0, self.cronometro_ult - tempo_por_frame)
        if self.alvo == None or self.cronometro > 0:
            return None
        if self.petrificado == True:
            self.cronometro = self.tempo_recarga * 1.5
            return Projetil(self.posicao, self.alvo, self.dano * 0.4, 300, "pedra") # estatua: pedra fraca
        self.cronometro = self.tempo_recarga
        return Projetil(self.posicao, self.alvo, self.dano, 650, "flecha") # acordado: flecha forte

    def pode_usar_ult(self, posicao_mouse):
        return self.cronometro_ult <= 0 and self.posicao.distance_to(posicao_mouse) <= self.alcance * 2

    def usar_ult(self, posicao_mouse):
        return None # cada heroi faz a sua

    def desenhar(self, tela):
        if self.petrificado == True:
            imagem = self.imagem_pedra
        elif self.andando:
            frames = self.imagens_andando[self.direcao]
            imagem = frames[self.frame_atual % len(frames)]
        else:
            imagem = self.imagens[self.direcao]
        tela.blit(imagem, imagem.get_rect(center=self.posicao))

    def desenhar_acordado(self, tela, posicao_mouse):
        pygame.draw.circle(tela, WHITE, self.posicao, self.alcance, 1) # raio de visao
        pygame.draw.ellipse(tela, (90, 220, 230), (self.posicao.x - 20, self.posicao.y + 18, 40, 16), 2) # anel no pe
        if self.pode_usar_ult(posicao_mouse) == True:
            cor = WHITE
        else:
            cor = RED
        pygame.draw.circle(tela, cor, posicao_mouse, 70, 1) # mira da ult


class Arqueira(Heroi): # LONGO ALCANCE, DANO MEDIO
    def __init__(self, posicao, nome="Finn"):
        super().__init__(nome, "o Arqueiro", posicao, "assets/images/archer", 140, 150, 20, 1.0, "Chuva de Flechas", 15) # VALORES DE REFERENCIA, PROVAVELMENTE SERAO ALTERADOS

    def usar_ult(self, posicao_mouse):
        if self.pode_usar_ult(posicao_mouse) == False:
            return None
        self.cronometro_ult = self.tempo_ult
        return Chuva_De_Flechas(posicao_mouse, 70, self.dano * 0.75)


class Feiticeira(Heroi):
    def __init__(self, posicao, nome="Lyra"):
        super().__init__(nome, "a Feiticeira", posicao, "assets/images/lyra", 140, 180, 20, 1.0, "Onda Congelante", 15)
        self.tempo_area_ult = 0

    def usar_ult(self, inimigos):
        if self.cronometro_ult > 0:
            return False

        self.cronometro_ult = self.tempo_ult
        self.tempo_area_ult = 3
        for inimigo in inimigos:
            if self.posicao.distance_to(inimigo.posicao) <= self.alcance:
                inimigo.congelar(3)
            
        return True

    def atualizar_tempo_ult(self, dt):
        if self.tempo_area_ult > 0:
            self.tempo_area_ult -= dt

            if self.tempo_area_ult < 0:
                self.tempo_area_ult = 0

    def desenhar_acordado(self, tela, posicao_mouse):
        pygame.draw.circle(tela, WHITE, self.posicao, self.alcance, 1)
        pygame.draw.ellipse(
            tela,
            (90, 220, 230),
            (self.posicao.x - 20, self.posicao.y + 18, 40, 16),
            2
        )