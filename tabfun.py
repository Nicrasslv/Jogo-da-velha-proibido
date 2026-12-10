def tabuleiro_cheio(tabuleiro, LINHAS):
    ganhador="empate"
    for linha in range(LINHAS):
        for coluna in range(LINHAS):
            if tabuleiro[linha][coluna] is None:
                return None
    return "empate"
def verificar_vencedor(LINHAS, tabuleiro):
    for linha in range(LINHAS):
        if tabuleiro[linha][0] is not None:
            if tabuleiro[linha][0]==tabuleiro[linha][1]==tabuleiro[linha][2]==tabuleiro[linha][3]==tabuleiro[linha][4]:
                ganhador=tabuleiro[linha][0]
                return ganhador
    for coluna in range(LINHAS):
        if tabuleiro[0][coluna] is not None:
            if tabuleiro[0][coluna]==tabuleiro[1][coluna]==tabuleiro[2][coluna]==tabuleiro[3][coluna]==tabuleiro[4][coluna]:
                ganhador=tabuleiro[0][coluna]
                return ganhador
    if tabuleiro[0][0] is not None:
        if tabuleiro[0][0]==tabuleiro[1][1]==tabuleiro[2][2]==tabuleiro[3][3]==tabuleiro[4][4]:
            ganhador=tabuleiro[0][0]
            return ganhador
    if tabuleiro[0][4] is not None:
        if tabuleiro[0][4]==tabuleiro[1][3]==tabuleiro[2][2]==tabuleiro[3][1]==tabuleiro[4][0]:
            ganhador=tabuleiro[0][4]
            return ganhador
    if tabuleiro[0][2] is not None:
        if tabuleiro[0][2]==tabuleiro[1][1]==tabuleiro[2][0]==tabuleiro[1][3]==tabuleiro[2][4]:
            ganhador=tabuleiro[0][2]
            return ganhador
    if tabuleiro[1][2] is not None:
        if tabuleiro[1][2]==tabuleiro[2][1]==tabuleiro[3][0]==tabuleiro[2][3]==tabuleiro[3][4]:
            ganhador=tabuleiro[1][2]
            return ganhador
    if tabuleiro[2][2] is not None:
        if tabuleiro[2][2]==tabuleiro[3][1]==tabuleiro[4][0]==tabuleiro[3][3]==tabuleiro[4][4]:
            ganhador=tabuleiro[2][2]
            return ganhador
    if tabuleiro[4][2] is not None:
        if tabuleiro[4][2]==tabuleiro[3][1]==tabuleiro[2][0]==tabuleiro[3][3]==tabuleiro[2][4]:
            ganhador=tabuleiro[4][2]
            return ganhador
    if tabuleiro[3][2] is not None:
        if tabuleiro[3][2]==tabuleiro[2][1]==tabuleiro[1][0]==tabuleiro[2][3]==tabuleiro[1][4]:
            ganhador=tabuleiro[3][2]
            return ganhador
    if tabuleiro[2][2] is not None:
        if tabuleiro[2][2]==tabuleiro[1][1]==tabuleiro[0][0]==tabuleiro[1][3]==tabuleiro[0][4]:
            ganhador=tabuleiro[2][2]
            return ganhador
    return None
def salvar_jogada(linha, coluna, jogador, tabuleiro):
    tabuleiro[linha][coluna]=jogador
    return tabuleiro
def casa_clicada(posi_x, posi_y, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_TAB, TAMANHO_DA_CASA):
    if posi_x>MARGEM_LARGURA and posi_x<MARGEM_LARGURA+TAMANHO_TAB and posi_y>MARGEM_ALTURA and posi_y<MARGEM_ALTURA+TAMANHO_TAB:
        coluna=int((posi_x-MARGEM_LARGURA)//TAMANHO_DA_CASA)
        linha=int((posi_y-MARGEM_ALTURA)//TAMANHO_DA_CASA)
        return (linha, coluna)
