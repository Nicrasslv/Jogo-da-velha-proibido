import pygame
import sys
pygame.init()



#cores
BRANCO=(255,255,255)
PRETO=(0,0,0)
AZUL=(0,0,255)
VERMELHO=(255,0,0)
LARGURA=1600
ALTURA=1000
TAMANHO_TAB=800
tela=pygame.display.set_mode((LARGURA,ALTURA))
rodando=True
tabuleiro=([None]*5 for _ in range(5))
while rodando:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            rodando=False
    tela.fill(BRANCO)
    pygame.display.flip()
pygame.quit()
sys.exit()

