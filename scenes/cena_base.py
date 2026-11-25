#classe mãe de todas as cenas (Menu, Jogo, Game Over, Vitória), cada cena herda daqui e só muda os métodos que precisar. O main.py chama esses tres metodos de baixo a cada frame, sempre nesta ordem

class CenaBase:
    def __init__(self):
        #pra trocar de cena, tem que colocar o nome dela aqui, tipo:"menu"
        #o nome precisa existir em criar_cena() la no main.py
        self.proxima_cena = None

    def tratar_eventos(self, eventos): #eventos -> lista do pygame.event.get()
        pass

    def atualizar(self, dt): #dt -> segundos desde o último frame
        pass

    def desenhar(self, tela):
        pass
