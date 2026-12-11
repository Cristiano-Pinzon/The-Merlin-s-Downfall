import os
import pygame
from constants import *
from classes.Classe_projetil import Projetil
from classes.Classe_habilidades import Chuva_De_Flechas, Onda_Congelante, Tornado_De_Shurikens, Aura_Frenesi


class Heroi():
    def __init__(self, nome, titulo, posicao, pasta, velocidade, alcance, dano, tempo_recarga, nome_ult, tempo_ult):
        self.nome = nome
        self.titulo = titulo
        self.posicao = pygame.Vector2(posicao)
        self.velocidade_base = velocidade
        self.velocidade = velocidade
        self.alcance = alcance
        self.dano_base = dano
        self.dano = dano
        self.tempo_recarga_base = tempo_recarga
        self.tempo_recarga = tempo_recarga
        self.nivel_upgrade = 0
        self.max_upgrades = 5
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

    def custo_upgrade(self):
        if self.nivel_upgrade >= self.max_upgrades:
            return None
        custos = [100, 200, 350, 550, 800]
        return custos[self.nivel_upgrade]

    def evoluir(self):
        if self.nivel_upgrade >= self.max_upgrades:
            return False
        self.nivel_upgrade += 1
        self.dano = round(self.dano_base * (1 + 0.20 * self.nivel_upgrade), 1)
        self.tempo_recarga = round(self.tempo_recarga_base / (1 + 0.15 * self.nivel_upgrade), 3)
        self.velocidade = round(self.velocidade_base * (1 + 0.08 * self.nivel_upgrade), 1)
        return True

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

    def mover(self, teclas, tempo_por_frame, colisao=None):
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
            nova_posicao = self.posicao + movimento.normalize() * self.velocidade * tempo_por_frame
            if colisao != None:
                nova_posicao = colisao.mover(self.posicao, nova_posicao)
            self.posicao = nova_posicao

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
        pygame.draw.ellipse(tela, (90, 220, 230), (int(self.posicao.x) - 20, int(self.posicao.y) + 18, 40, 16), 2) # anel no pe
        if self.pode_usar_ult(posicao_mouse) == True:
            cor = WHITE
        else:
            cor = RED
        pygame.draw.circle(tela, cor, posicao_mouse, 70, 1) # mira da ult


class Arqueira(Heroi): # LONGO ALCANCE, DANO MEDIO
    def __init__(self, posicao, nome="Robin Rude"):
        super().__init__(nome, "o Arqueiro", posicao, "assets/images/herois/archer", 140, 150, 20, 1.0, "Chuva de Flechas", 15) # VALORES DE REFERENCIA, PROVAVELMENTE SERAO ALTERADOS

    def usar_ult(self, posicao_mouse):
        if self.pode_usar_ult(posicao_mouse) == False:
            return None
        self.cronometro_ult = self.tempo_ult
        return Chuva_De_Flechas(posicao_mouse, 70, self.dano * 0.75)

class Feiticeira(Heroi):
    def __init__(self, posicao, nome="Elsa"):
        super().__init__(nome, "a Feiticeira", posicao, "assets/images/herois/lyra", 140, 180, 20, 1.0, "Onda Congelante", 15)

    def atacar(self, tempo_por_frame):
        self.cronometro -= tempo_por_frame
        self.cronometro_ult = max(0, self.cronometro_ult - tempo_por_frame)
        if self.alvo == None or self.cronometro > 0:
            return None
        if self.petrificado == True:
            self.cronometro = self.tempo_recarga * 1.5
            return Projetil(self.posicao, self.alvo, self.dano * 0.4, 300, "orbe_azul")
        self.cronometro = self.tempo_recarga
        return Projetil(self.posicao, self.alvo, self.dano, 650, "orbe_azul")

    def usar_ult(self, inimigos):
        if self.cronometro_ult > 0:
            return None

        self.cronometro_ult = self.tempo_ult
        for inimigo in inimigos:
            if self.posicao.distance_to(inimigo.posicao) <= self.alcance:
                inimigo.congelar(3)

        return Onda_Congelante(self.posicao, self.alcance, 3.0)

    def desenhar_acordado(self, tela, posicao_mouse):
        pygame.draw.circle(tela, WHITE, self.posicao, self.alcance, 1)
        pygame.draw.ellipse(tela, (90, 220, 230), (int(self.posicao.x) - 20, int(self.posicao.y) + 18, 40, 16), 2)

class Ninja(Heroi):
    def __init__(self, posicao, nome="Kael"):
        # Mais rapido (200) e ataque veloz (0.55s), com alcance medio (160)
        super().__init__(nome, "o Ninja", posicao, "assets/images/herois/ninja", 200, 160, 18, 0.55, "Tornado de Shurikens", 12)
        self.alcance_shuriken = 160
        self.alcance_espada = 48
        self.tempo_avanço = 0.0
        self.direcao_avanço = pygame.Vector2(0, 0)

    def encontrar_alvo(self, inimigos):
        self.alcance = self.alcance_shuriken if self.petrificado else self.alcance_espada
        super().encontrar_alvo(inimigos)

    def atacar(self, tempo_por_frame):
        self.cronometro -= tempo_por_frame
        self.cronometro_ult = max(0, self.cronometro_ult - tempo_por_frame)
        self.tempo_avanço = max(0.0, self.tempo_avanço - tempo_por_frame)
        if self.alvo == None or self.cronometro > 0:
            return None
        if self.petrificado == True:
            self.cronometro = self.tempo_recarga * 1.5
            return Projetil(self.posicao, self.alvo, self.dano * 0.4, 300, "shuriken")
        self.cronometro = self.tempo_recarga
        direcao_alvo = self.alvo.posicao - self.posicao
        if direcao_alvo.length() > 0:
            self.direcao_avanço = direcao_alvo.normalize()
        self.tempo_avanço = 0.12
        if abs(direcao_alvo.x) > abs(direcao_alvo.y):
            self.direcao = "east" if direcao_alvo.x > 0 else "west"
        else:
            self.direcao = "south" if direcao_alvo.y > 0 else "north"
        return Projetil(self.posicao, self.alvo, self.dano * 1.0, 0, "corte")

    def usar_ult(self, inimigos):
        if self.cronometro_ult > 0:
            return None
        self.cronometro_ult = self.tempo_ult
        return Tornado_De_Shurikens(self, self.alcance_shuriken, self.dano * 0.85, 2.5)

    def desenhar(self, tela):
        if self.petrificado == True:
            imagem = self.imagem_pedra
        elif self.andando:
            frames = self.imagens_andando[self.direcao]
            imagem = frames[self.frame_atual % len(frames)]
        else:
            imagem = self.imagens[self.direcao]
        deslocamento = pygame.Vector2(0, 0)
        if self.tempo_avanço > 0 and not self.petrificado:
            progresso = self.tempo_avanço / 0.12
            deslocamento = self.direcao_avanço * (10 * (1.0 - abs(2 * progresso - 1)))
        tela.blit(imagem, imagem.get_rect(center=self.posicao + deslocamento))

    def desenhar_acordado(self, tela, posicao_mouse):
        pygame.draw.circle(tela, WHITE, self.posicao, self.alcance_espada, 1)
        pygame.draw.ellipse(tela, (90, 220, 230), (int(self.posicao.x) - 20, int(self.posicao.y) + 18, 40, 16), 2)

class Clerigo(Heroi):
    def __init__(self, posicao, nome="Bastião"):
        # Velocidade media (150), maior alcance do time (190), dano moderado (18) e recarga (1.1s)
        super().__init__(nome, "o Clérigo", posicao, "assets/images/herois/clérigo", 150, 190, 18, 1.1, "Aura de Frenesi", 18)

    def atacar(self, tempo_por_frame):
        self.cronometro -= tempo_por_frame
        self.cronometro_ult = max(0, self.cronometro_ult - tempo_por_frame)
        if self.alvo == None or self.cronometro > 0:
            return None
        if self.petrificado == True:
            self.cronometro = self.tempo_recarga * 1.5
            return Projetil(self.posicao, self.alvo, self.dano * 0.4, 300, "luz_sagrada")
        self.cronometro = self.tempo_recarga
        return Projetil(self.posicao, self.alvo, self.dano, 650, "luz_sagrada")

    def usar_ult(self, herois):
        if self.cronometro_ult > 0:
            return None
        self.cronometro_ult = self.tempo_ult
        return Aura_Frenesi(self.posicao, self.alcance, herois, 5.0)

    def desenhar_acordado(self, tela, posicao_mouse):
        pygame.draw.circle(tela, WHITE, self.posicao, self.alcance, 1)
        pygame.draw.ellipse(tela, (80, 180, 255), (int(self.posicao.x) - 20, int(self.posicao.y) + 18, 40, 16), 2)