import sys
import pygame
from constants import *
from scenes.menu import Menu
from scenes.jogo import Jogo
from scenes.parabens import Parabens
from scenes.selecao_mapa import SelecaoMapa
from scenes.como_jogar import ComoJogar
from scenes.game_over import GameOver
from scenes.vitoria import Vitoria
from scenes.creditos import Creditos

#no windows com zoom de 125%/150% a janela fica maior que a tela
if sys.platform == "win32":
    import ctypes
    ctypes.windll.user32.SetProcessDPIAware()

pygame.init()

#SCALED escala o jogo (1312x810) para o tamanho da tela mantendo a proporção
#e já converte a posição do mouse, então as cenas não precisam mudar.
#Troque COMECAR_EM_TELA_CHEIA para False se quiser abrir em janela (F11 alterna).
COMECAR_EM_TELA_CHEIA = True
flags = pygame.SCALED
if COMECAR_EM_TELA_CHEIA:
    flags |= pygame.FULLSCREEN
tela = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), flags)
pygame.display.set_caption("The Merlin's Downfall")
pygame.display.set_icon(pygame.image.load(f"{IMAGES_PATH}/game_icon.jpg"))

clock = pygame.time.Clock()


#pra colocar outra cena precisa importar a classe lá em cima e adicionar um if aqui
def criar_cena(nome, cena_anterior=None):
    if nome == "menu":
        return Menu()
    if nome == "selecao_mapa":
        return SelecaoMapa()
    if nome == "como_jogar":
        return ComoJogar()
    if nome == "creditos":
        return Creditos()
    if nome == "jogo":
        mapa_escolhido = None  #sem escolha (ex: atalho de teste), o Jogo sorteia
        if isinstance(cena_anterior, SelecaoMapa):
            mapa_escolhido = cena_anterior.mapa_escolhido
        return Jogo(mapa_escolhido)
    if nome == "game_over":
        return GameOver()
    if nome == "vitoria":
        return Vitoria()
    if nome == "parabens":
        return Parabens()
    raise ValueError(f"Cena desconhecida: {nome}")


cena_atual = criar_cena("menu")  #precisa vir depois do set_mode, por causa do .convert()
rodando = True

while rodando:
    dt = clock.tick(FPS) / 1000  #limita o FPS e devolve o tempo do frame em segundos

    #pega os eventos uma vez por frame. Fechar a janela vale para qualquer cena
    eventos = pygame.event.get()
    for evento in eventos:
        if evento.type == pygame.QUIT:
            rodando = False
        elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_F11:
            pygame.display.toggle_fullscreen()  #F11 alterna tela cheia/janela

    cena_atual.tratar_eventos(eventos)
    cena_atual.atualizar(dt)
    cena_atual.desenhar(tela)
    pygame.display.update()

    #troca de cena se a cena atual pedir
    if cena_atual.proxima_cena is not None:
        cena_atual = criar_cena(cena_atual.proxima_cena, cena_atual)

pygame.quit()