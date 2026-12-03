import pygame
import sys
pygame.init()



#cores
BRANCO=(255,255,255)
PRETO=(0,0,0)
AZUL=(0,0,255)
VERMELHO=(255,0,0)
CINZA=(50,50,50)
#tamanho base da tela e tabuleiro
LARGURA=1600

ALTURA=1000

TAMANHO_TAB=800
#Restante do espaço da tela ja sem o tabuleiro
MARGEM_LARGURA=(LARGURA-TAMANHO_TAB)/2

MARGEM_ALTURA=(ALTURA-TAMANHO_TAB)/2
#linhas do tabuleiro
LINHAS=5
#tamanho de cada casa do tabuleiro
TAMANHO_DA_CASA=TAMANHO_TAB/LINHAS
#tela
tela=pygame.display.set_mode((LARGURA,ALTURA))
#função para desenhar o tabuleiro
def desenhar_tabuleiro():
    tela.fill(BRANCO)
    pygame.draw.rect(tela, CINZA, (MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_TAB, TAMANHO_TAB))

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

