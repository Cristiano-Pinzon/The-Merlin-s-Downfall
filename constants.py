SCREEN_WIDTH = 1312
SCREEN_HEIGHT = 810
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 120, 255)
RED = (220, 50, 50)
YELLOW = (255, 255, 0)
ROXO_CLARO = (120, 80, 200)
ROXO_ESCURO = (70, 40, 140)

IMAGES_PATH = "assets/images"
SOUNDS_PATH = "assets/sounds"
MUSIC_PATH = "assets/music"

#caminho dos inimigos no mapa (coordenadas em pixels da tela, o map.jpeg tem o mesmo tamanho da tela)
#o inimigo nasce no primeiro ponto e anda em linha reta de um ponto para o próximo
WAYPOINTS = [
    (150, 180),   #saída do portal
    (300, 180),
    (300, 600),
    (600, 600),
    (600, 265),
    (895, 265),
    (895, 555),
    (1140, 555),
    (1140, 490),  #porta da torre (fim do caminho)
]

VIDA_JOGADOR = 100
MOEDAS_INICIAIS = 100



FONTS_PATH = "assets/fonts"
