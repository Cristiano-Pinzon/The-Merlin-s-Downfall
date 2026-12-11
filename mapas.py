from constants import WAYPOINTS

#os 3 mapas do jogo, o jogo.py sorteia um quando a partida começa
#waypoints: caminho dos inimigos (o primeiro é o portal e o último a porta da torre)
#herois: onde cada herói começa como estátua (fora do caminho)
#torre: ponto de referência da torre (porta)
#feiticeiro: onde ficam os pés do feiticeiro (ao lado do caminho). A telecinese sai do cajado dele
#areia: se as estações também pintam a areia (só o deserto)
#casas: x do meio, janelas (x, y, largura, altura) e chaminé de cada casa
#milho: pontos da borda de cada plantação
#animais: tipo, x, y e pra que lado está virado (em pixels pequenos do mapa)
CENARIOS = {
    "vila": {
        "imagem": "map_sem_fumaca.png",
        "waypoints": WAYPOINTS,  #o caminho da vila fica no constants.py
        "herois": [(450, 420), (750, 420), (1010, 380), (600, 320)],
        "torre": (1140, 490),
        "feiticeiro": (1200, 525),
        "areia": False,
        "casas": [
            {"x": 617, "janelas": [(583, 148, 14, 11), (636, 148, 15, 11)], "chamine": (638, 68)},
            {"x": 788, "janelas": [(752, 148, 14, 11), (810, 148, 13, 11)], "chamine": (810, 76)},
            {"x": 990, "janelas": [(956, 148, 13, 10), (1011, 148, 14, 10)], "chamine": (1014, 76)},
            {"x": 1242, "janelas": [(1220, 122, 12, 10), (1252, 122, 11, 9)], "chamine": (1254, 55)},
            {"x": 771, "janelas": [(738, 734, 13, 10), (792, 735, 13, 9)], "chamine": None},
            {"x": 1205, "janelas": [(1174, 742, 10, 8), (1226, 742, 11, 8)], "chamine": (1224, 667)},
        ],
        "limites": (0, 0, 1312, 810),
        "obstaculos": [
            #casas
            (568, 88, 102, 90), (738, 92, 102, 85), (942, 90, 102, 87), (1205, 68, 78, 78),
            (725, 680, 96, 82), (1155, 670, 100, 98),
            #torre e pedras
            (1078, 200, 122, 297), (1018, 435, 42, 58), (1224, 435, 34, 68),
            #árvores (faixas das bordas)
            (240, 0, 1072, 85), (1085, 65, 70, 70), (1245, 165, 67, 460), (180, 680, 880, 130), (1060, 625, 252, 185)],
        "milho": [
            [(945, 204), (978, 194), (1022, 197), (1054, 208), (1064, 236), (1058, 272), (1040, 300), (1002, 308), (964, 302), (942, 278), (934, 242)],
            [(896, 606), (930, 594), (978, 598), (1026, 594), (1072, 600), (1092, 614), (1084, 636), (1046, 646), (990, 642), (938, 646), (902, 634)],
            [(355, 236), (400, 226), (470, 230), (530, 224), (556, 240), (560, 290), (552, 340), (520, 368), (450, 372), (385, 366), (350, 340), (342, 285)],
            [(648, 482), (700, 472), (770, 476), (830, 470), (852, 486), (848, 520), (822, 546), (750, 542), (680, 548), (645, 530)],
        ],
        "animais": [],
    },
    "montanha": {
        "imagem": "mapa_montanha.png",
        "waypoints": [(70, 270), (420, 270), (420, 480), (180, 480), (180, 640), (700, 640), (700, 340), (1000, 340), (1000, 610), (1170, 610), (1170, 520)],
        "herois": [(300, 375), (850, 440), (450, 580), (560, 320)],
        "torre": (1170, 515),
        "feiticeiro": (1245, 550),
        "areia": False,
        "casas": [
            {"x": 628, "janelas": [(610, 250, 8, 6), (640, 250, 8, 6), (628, 234, 2, 2)], "chamine": (644, 216)},
            {"x": 974, "janelas": [(954, 254, 8, 6), (988, 254, 8, 6), (974, 238, 2, 2)], "chamine": (992, 220)},
            {"x": 168, "janelas": [(150, 402, 8, 6), (180, 402, 8, 6), (168, 386, 2, 2)], "chamine": (184, 368)},
            {"x": 868, "janelas": [(850, 768, 8, 6), (880, 768, 8, 6), (868, 752, 2, 2)], "chamine": (884, 734)},
            {"x": 814, "janelas": [(794, 578, 8, 6), (828, 578, 8, 6), (814, 562, 2, 2)], "chamine": (832, 544)},
            {"x": 940, "janelas": [(938, 52, 6, 8), (938, 72, 6, 8), (870, 80, 6, 8), (870, 100, 6, 8), (1006, 80, 6, 8), (1006, 100, 6, 8)], "chamine": None},  #fortaleza
        ],
        "limites": (0, 165, 1275, 605),  #em cima ficam as montanhas, na direita e embaixo as pedras da borda
        "obstaculos": [
            #casas
            (590, 205, 78, 70), (935, 210, 80, 68), (130, 358, 78, 70), (775, 535, 82, 67), (830, 725, 78, 70),
            #torre e pedras
            (1125, 305, 95, 220), (1078, 480, 40, 55), (1232, 490, 32, 40),
            #cerca do curral das ovelhas (tem um vão embaixo)
            (480, 375, 162, 12), (480, 375, 10, 155), (632, 375, 10, 155), (480, 512, 72, 18), (572, 512, 70, 18),
            #pinheiros
            (460, 180, 95, 60), (680, 180, 85, 70), (760, 210, 165, 70), (1015, 185, 200, 95), (1195, 205, 80, 150),
        ],
        "milho": [],
        "animais": [("ovelha", 255, 212, 1), ("ovelha", 282, 206, -1), ("ovelha", 306, 220, 1),
                    ("ovelha", 262, 240, -1), ("ovelha", 294, 250, 1), ("ovelha", 312, 240, -1)],
    },
    "deserto": {
        "imagem": "mapa_deserto.png",
        "waypoints": [(70, 620), (260, 620), (260, 250), (560, 250), (560, 560), (860, 560), (860, 640), (1160, 640), (1160, 540)],
        "herois": [(410, 410), (710, 470), (1010, 520), (1010, 330)],
        "torre": (1160, 535),
        "feiticeiro": (1240, 585),
        "areia": True,
        "limites": (0, 60, 1275, 710),
        "obstaculos": [
            #barracas (uma caixa por barraca, o vão entre elas fica livre) e tendas
            (230, 86, 64, 58), (306, 98, 64, 57), (382, 86, 64, 59), (270, 146, 64, 59), (642, 80, 320, 82),
            #muro em ruínas
            (700, 372, 182, 30),
            #torre e pedras
            (1112, 310, 98, 235), (1068, 523, 32, 42), (1224, 507, 28, 38),
            #cactos
            (188, 210, 26, 32), (345, 305, 28, 43), (303, 470, 28, 38), (340, 490, 30, 42), (388, 500, 28, 36),
            (700, 175, 28, 37), (915, 310, 28, 30), (955, 305, 28, 42), (897, 490, 28, 32), (950, 497, 28, 32),
            (590, 685, 30, 33), (135, 525, 28, 42),
        ],
        "casas": [],
        "milho": [],
        "animais": [("camelo", 240, 100, -1), ("camelo", 262, 92, 1), ("camelo", 520, 104, 1), ("camelo", 300, 396, -1)],
    },
}

#todo mapa tem as 10 fases: a corrupção avança (x na tela, 0 = mapa normal) e as estações vão girando
FASES = {
    1: {"nome": "O Cerco", "corrupcao": 0, "estacao": "verao"},
    2: {"nome": "A Sombra Chega", "corrupcao": 300, "estacao": "outono"},
    3: {"nome": "O Caminho Escurece", "corrupcao": 390, "estacao": "inverno"},
    4: {"nome": "As Primeiras Casas", "corrupcao": 480, "estacao": "primavera"},
    5: {"nome": "A Terra Dividida", "corrupcao": 570, "estacao": "verao"},
    6: {"nome": "A Noite Roxa", "corrupcao": 660, "estacao": "outono"},
    7: {"nome": "O Campo Perdido", "corrupcao": 750, "estacao": "inverno"},
    8: {"nome": "O Ultimo Caminho", "corrupcao": 840, "estacao": "primavera"},
    9: {"nome": "Diante da Torre", "corrupcao": 930, "estacao": "verao"},
    10: {"nome": "A Queda de Merlin", "corrupcao": 1020, "estacao": "outono"},
}