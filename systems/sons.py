import pygame
from constants import SOUNDS_PATH

#volume de cada efeito (0.0 a 1.0). ataques comuns tocam muito, entao ficam mais baixos
VOLUMES = {
    "flecha": 0.25, "pedra": 0.15, "shuriken": 0.2, "orbe_magico": 0.25,
    "luz_sagrada": 0.25, "corte": 0.3,
    "ult_chuva_flechas": 0.6, "ult_onda_congelante": 0.6, "ult_tornado": 0.6, "ult_aura_frenesi": 0.6,
    "inimigo_morre": 0.35, "dano_torre": 0.6, "moeda": 0.3, "upgrade": 0.5,
    "troca_heroi": 0.4, "heroi_desperta": 0.5, "vitoria": 0.6, "game_over": 0.6,
}

#tipo do projetil (Classe_projetil) -> nome do som
SOM_DO_PROJETIL = {
    "flecha": "flecha", "pedra": "pedra", "shuriken": "shuriken",
    "orbe_azul": "orbe_magico", "luz_sagrada": "luz_sagrada", "corte": "corte",
}

#classe da ult (Classe_habilidades) -> nome do som
SOM_DA_ULT = {
    "Chuva_De_Flechas": "ult_chuva_flechas", "Onda_Congelante": "ult_onda_congelante",
    "Tornado_De_Shurikens": "ult_tornado", "Aura_Frenesi": "ult_aura_frenesi",
}

INTERVALO_MINIMO = 0.06  #segundos: o mesmo som nao repete mais rapido que isso (evita barulheira)


class Sons():
    def __init__(self):
        self.sons = {}
        self.ultimo_toque = {}
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            pygame.mixer.set_num_channels(16)  #permite varios sons ao mesmo tempo
        except pygame.error:
            return  #pc sem som: o jogo roda normal, so que mudo
        for nome, volume in VOLUMES.items():
            try:
                som = pygame.mixer.Sound(f"{SOUNDS_PATH}/{nome}.wav")
                som.set_volume(volume)
                self.sons[nome] = som
            except (pygame.error, FileNotFoundError):
                print(f"[sons] nao achei {nome}.wav em {SOUNDS_PATH}")

    def tocar(self, nome):
        som = self.sons.get(nome)
        if som is None:
            return
        agora = pygame.time.get_ticks() / 1000
        if agora - self.ultimo_toque.get(nome, -1) < INTERVALO_MINIMO:
            return
        self.ultimo_toque[nome] = agora
        som.play()

    def tocar_projetil(self, projetil):
        self.tocar(SOM_DO_PROJETIL.get(projetil.tipo))

    def tocar_ult(self, ult):
        self.tocar(SOM_DA_ULT.get(type(ult).__name__))
