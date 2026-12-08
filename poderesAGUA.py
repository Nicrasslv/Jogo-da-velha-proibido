import pygame

#geral
cor_poderagua = (0, 191, 255)
movimento_tsunami = 0
tsunami_ativo = False
tsunami_linha = None
tsunami_coluna = None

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


        

