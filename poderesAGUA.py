import pygame

#geral
cor_poderagua = (0, 191, 255)
movimento_tsunami = 0
tsunami_ativo = False
tsunami_linha = None
tsunami_coluna = None
armadilha_linha = None
armadilha_coluna = None
armadilha_ativada = False
contador_armadilha = 0

#poder 1: tsunami
def iniciar_tsunami(linha, coluna):
    global movimento_tsunami, tsunami_ativo, tsunami_linha, tsunami_coluna
    tsunami_linha = linha #fileira
    tsunami_coluna = coluna #posição de lado
    movimento_tsunami = 0
    tsunami_ativo = True

def atualizar_tsunami(tabuleiro):
    global movimento_tsunami, tsunami_ativo
    if tsunami_ativo:
        movimento_tsunami += 5
        if movimento_tsunami >= 40:
            tabuleiro[tsunami_linha][tsunami_coluna] = None
        if movimento_tsunami >= 160:
            tsunami_ativo = False

def desenhar_tsunami(tela, margem_largura, margem_altura, tamanho_casa):
    if tsunami_ativo:
        x = margem_largura + (tamanho_casa * tsunami_coluna)
        y = margem_altura + (tamanho_casa * tsunami_linha)
        pygame.draw.rect(tela, cor_poderagua, (x + tamanho_casa - movimento_tsunami, y, 40, tamanho_casa))

#poder 2: armadilha

def colocar_armadilha(linha, coluna):
    global armadilha_linha, armadilha_coluna
    armadilha_linha = linha
    armadilha_coluna = coluna

def verificar_armadilha(linha, coluna):
    global armadilha_ativada, contador_armadilha
    if linha == armadilha_linha and coluna == armadilha_coluna:
        armadilha_ativada = True
        contador_armadilha = 0

def atualizar_armadilha(tabuleiro):
    global contador_armadilha, armadilha_ativada, armadilha_linha, armadilha_coluna
    if armadilha_ativada:
        contador_armadilha += 1
        if contador_armadilha >= 60:
            tabuleiro[armadilha_linha][armadilha_coluna] = "O"
            armadilha_ativada = False
            armadilha_linha = None
            armadilha_coluna = None

def desenhar_armadilha(tela, margem_largura, margem_altura, tamanho_casa):
    if armadilha_ativada:
        x = margem_largura + (tamanho_casa * armadilha_coluna)
        y = margem_altura + (tamanho_casa * armadilha_linha)
        altura = tamanho_casa * contador_armadilha / 60
        pygame.draw.rect(tela, cor_poderagua, (x, y + tamanho_casa - altura, tamanho_casa, altura))








        

