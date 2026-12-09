import pygame

LARANJA = (255, 140, 0)
LINHAS = 5

matriz_fogo = [[0] * LINHAS for _ in range(LINHAS)]


def queimar_3x3(tabuleiro, linha_centro, coluna_centro):
    for l in range(linha_centro - 1, linha_centro + 2):
        for c in range(coluna_centro - 1, coluna_centro + 2):
            if 0 <= l < LINHAS and 0 <= c < LINHAS:
                tabuleiro[l][c] = None
                matriz_fogo[l][c] = 0


def queimar_casa_temporaria(tabuleiro, linha, coluna):
    tabuleiro[linha][coluna] = tabuleiro[linha][coluna]  # Mantém o valor da casa, mas marca como queimada
    matriz_fogo[linha][coluna] = 2


def atualizar_fogo():
    for l in range(LINHAS):
        for c in range(LINHAS):
            if matriz_fogo[l][c] > 0:
                matriz_fogo[l][c] -= 1


def desenhar_fogo(tela, margem_largura, margem_altura, tamanho_casa):
    for l in range(LINHAS):
        for c in range(LINHAS):
            if matriz_fogo[l][c] > 0:
                x = margem_largura + (tamanho_casa * c)
                y = margem_altura + (tamanho_casa * l)
                pygame.draw.rect(tela, LARANJA, (x, y, tamanho_casa, tamanho_casa))