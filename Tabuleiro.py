import pygame
import sys
pygame.init()



#cores
BRANCO=(255,255,255)
PRETO=(0,0,0)
AZUL=(0,0,255)
VERMELHO=(255,0,0)
tela=pygame.display.set_mode((900,900))
rodando=True
while rodando:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            rodando=false
    tela.fill(BRANCO)
    pygame.display.flip()
pygame.quit()
sys.exit()

