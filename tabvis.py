import pygame
import sys
BRANCO=(255,255,255)
PRETO=(0,0,0)
AZUL=(0,0,255)
VERMELHO=(255,0,0)
CINZA=(50,50,50)
VERDE=(0,255,0)
CINZA_CLARO=(240,240,240)
VERDE_ESCURO=(0,200,0)
AZUL_CLARO=(0,200,255)
VERMELHO_CLARO=(255,200,0)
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


def interface_dos_texto(AZUL_CLARO, VERMELHO_CLARO, PRETO, tela):
    fonte=pygame.font.SysFont(None, 30)
    A1=fonte.render("Furia De Poseidon - 2 MP - 1", True, AZUL_CLARO)
    A2=fonte.render("Caminho Sem Volta - 4 MP - 2", True, AZUL_CLARO)
    F1=fonte.render("Labareda Bloqueadora - 2 MP - 2", True, VERMELHO_CLARO)
    F2=fonte.render("Os Nonos Do Inferno - 4 MP - 1", True, VERMELHO_CLARO)
    C=fonte.render("Cancelar o poder - ESC", True, PRETO)
    RAF=fonte.render("Cheque qual time esta ganhando!", True, PRETO)
    RAF2=fonte.render("-TAB-", True, PRETO)
    RAF3=fonte.render("Time O VS Time X", True, PRETO)
    tela.blit(A1, (20, 450))
    tela.blit(A2, (20, 550))
    tela.blit(F2, (1220, 450))
    tela.blit(F1, (1220, 550))
    tela.blit(C,  (680, 50))
    tela.blit(RAF,(645, 940))
    tela.blit(RAF2, (780, 975))
    tela.blit(RAF3, (715, 905))
def desenhar_tabuleiro(BRANCO, CINZA, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_TAB, TAMANHO_DA_CASA, tela, LINHAS):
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
def desenhar_jogada(linha, coluna, jogador, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_DA_CASA):
    pos_x=MARGEM_LARGURA+(TAMANHO_DA_CASA*coluna)+TAMANHO_DA_CASA/2
    pos_y=MARGEM_ALTURA+(TAMANHO_DA_CASA*linha)+TAMANHO_DA_CASA/2
    if jogador=="X":
        pygame.draw.line(tela, VERMELHO, (pos_x-TAMANHO_DA_CASA/4, pos_y-TAMANHO_DA_CASA/4), (pos_x+TAMANHO_DA_CASA/4, pos_y+TAMANHO_DA_CASA/4), 5)
        pygame.draw.line(tela, VERMELHO, (pos_x-TAMANHO_DA_CASA/4, pos_y+TAMANHO_DA_CASA/4), (pos_x+TAMANHO_DA_CASA/4, pos_y-TAMANHO_DA_CASA/4), 5)
    elif jogador=="O":
        pygame.draw.circle(tela, AZUL, (int(pos_x), int(pos_y)), int(TAMANHO_DA_CASA/4), 5)
def desenhar_jogadas_salvas(LINHAS, tabuleiro):
    for linha in range(LINHAS):
        for coluna in range(LINHAS):
            jogador=tabuleiro[linha][coluna]
            if jogador is not None:
                desenhar_jogada(linha, coluna, jogador, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_DA_CASA)
def desenhar_reiniciar_e_sair(Ganhador):
    pygame.draw.rect(tela, CINZA, (600, 460, 180, 50))
    fonte=pygame.font.SysFont(None, 30)
    texto=fonte.render("Reiniciar", True, BRANCO)
    tela.blit(texto, (645, 475))
    pygame.draw.rect(tela, CINZA, (820, 460, 180, 50))
    texto2=fonte.render("Sair", True, BRANCO)
    if Ganhador is not "empate":
        texto3=fonte.render(f'a partida acabou, {Ganhador} ganhou!', True, VERDE_ESCURO)
        tela.blit(texto3, (650, 430))
    else:
        texto3=fonte.render(f'a partida acabou, empatou!', True, VERDE_ESCURO)
        tela.blit(texto3, (670, 430))
    tela.blit(texto2, (890, 475))
def desenhar_caixa_dos_botoes():
    pygame.draw.rect(tela, CINZA_CLARO, (580, 420, 440, 100))
    pygame.draw.rect(tela, (000, 200, 255), (580, 420, 440, 100), 5)