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

Jogador_atual="X"
#função para desenhar o tabuleiro
def desenhar_tabuleiro():
    tela.fill(BRANCO)
    pygame.draw.rect(tela, BRANCO, (MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_TAB, TAMANHO_TAB))
    #laço que vai desenhar as linhas, apesar de ser um tabuleiro 5x5 tem so 4 linhas horizontais e verticais por isso vai de 1 ate 4
    for i in range(1, LINHAS):
        #linhas verticais
        pos_x=MARGEM_LARGURA+(TAMANHO_DA_CASA*i)
        pygame.draw.line(tela, CINZA, (pos_x, MARGEM_ALTURA), (pos_x, MARGEM_ALTURA+TAMANHO_TAB), 5)
        #linhas horizontais
        pos_y=MARGEM_ALTURA+(TAMANHO_DA_CASA*i)
        pygame.draw.line(tela, CINZA, (MARGEM_LARGURA, pos_y), (MARGEM_LARGURA+TAMANHO_TAB, pos_y), 5)
def casa_clicada(posi_x, posi_y):
    if posi_x>MARGEM_LARGURA and posi_x<MARGEM_LARGURA+TAMANHO_TAB and posi_y>MARGEM_ALTURA and posi_y<MARGEM_ALTURA+TAMANHO_TAB:
        coluna=int((posi_x-MARGEM_LARGURA)//TAMANHO_DA_CASA)
        linha=int((posi_y-MARGEM_ALTURA)//TAMANHO_DA_CASA)
        return (linha, coluna)
def desenhar_jogada(linha, coluna, jogador):
    pos_x=MARGEM_LARGURA+(TAMANHO_DA_CASA*coluna)+TAMANHO_DA_CASA/2
    pos_y=MARGEM_ALTURA+(TAMANHO_DA_CASA*linha)+TAMANHO_DA_CASA/2
    if jogador=="X":
        pygame.draw.line(tela, VERMELHO, (pos_x-TAMANHO_DA_CASA/4, pos_y-TAMANHO_DA_CASA/4), (pos_x+TAMANHO_DA_CASA/4, pos_y+TAMANHO_DA_CASA/4), 5)
        pygame.draw.line(tela, VERMELHO, (pos_x-TAMANHO_DA_CASA/4, pos_y+TAMANHO_DA_CASA/4), (pos_x+TAMANHO_DA_CASA/4, pos_y-TAMANHO_DA_CASA/4), 5)
    elif jogador=="O":
        pygame.draw.circle(tela, AZUL, (int(pos_x), int(pos_y)), int(TAMANHO_DA_CASA/4), 5)
def salvar_jogada(linha, coluna, jogador):
    tabuleiro[linha][coluna]=jogador
    return tabuleiro
def desenhar_jogadas_salvas():
    for linha in range(LINHAS):
        for coluna in range(LINHAS):
            jogador=tabuleiro[linha][coluna]
            if jogador is not None:
                desenhar_jogada(linha, coluna, jogador)
rodando=True
ninguem_ganhou=True

tabuleiro=[[None]*5 for _ in range(5)]

while rodando:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            rodando=False
        if event.type==pygame.MOUSEBUTTONDOWN:
            posi_x, posi_y=pygame.mouse.get_pos()
            casa=casa_clicada(posi_x, posi_y)
            if casa:
                linha, coluna=casa
                print(f"casa clicada: linha {linha}, coluna {coluna}")
                if tabuleiro[linha][coluna] is None:
                    salvar_jogada(linha, coluna, Jogador_atual)
                    if Jogador_atual=="X":
                        Jogador_atual="O"
                    else:
                        Jogador_atual="X"
                    print(f"tabuleiro: {tabuleiro}")
    desenhar_tabuleiro()
    desenhar_jogadas_salvas()
    pygame.display.flip()
pygame.quit()
sys.exit()

