import pygame
import sys
import poderesFOGO 
import poderesAGUA 
import placarCSV
pygame.init()



#cores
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
pygame.display.set_caption("Jogo Da Velha Proibido")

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
def verificar_vencedor():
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
#função pra verificar se o tabuleiro ta cheio e se empatou
def tabuleiro_cheio():
    ganhador="empate"
    for linha in range(LINHAS):
        for coluna in range(LINHAS):
            if tabuleiro[linha][coluna] is None:
                return None
    return "empate"
#função para desenhar a caixa que vai guardar o botão de reiniciar e o botão
#função pra desenhar o quadrado para reiniciar o jogo
def desenhar_reiniciar_e_sair():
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
def interface_dos_texto():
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
#Mana 

mana_x1 = 100 #Água
mana_x2 = 1200 #Fogo
mana_y = 50
barrinha_comprimento = 300
qtd_quadradinhos = 6
largura_quadradinho = barrinha_comprimento // qtd_quadradinhos
cor_quadradinho = (30, 144, 255) #Água
cor_quadradinho2 = (255, 100, 0) #Fogo
cor_contorno = (10, 40, 120) #Água
cor_contorno2 = (120, 20, 0) #Fogo

#Mana de cada jogador e custos
mana_X = 6
mana_O = 6
custo_skill_fogo1 = 4
custo_skill_fogo2 = 2
custo_skill_agua1 = 2
custo_skill_agua2 = 4
jogadas_X = 0
jogadas_O = 0

#Função desenhar_mana() para criar a barrinha com os 6 quadradinhos (água e fogo)
def desenhar_mana():
    for i in range(6):
        pos_x1 = mana_x1 + (largura_quadradinho * i)
        if i < mana_O: #esse quadradinho está cheio? se sim, ele ganha a cor, se não, fica so com a borda
            pygame.draw.rect(tela, cor_quadradinho, (pos_x1, mana_y, largura_quadradinho, 50))
        pygame.draw.rect(tela, cor_contorno, (pos_x1, mana_y, largura_quadradinho, 50), 1)
        pos_x2 = mana_x2 + (largura_quadradinho * i)
        if i < mana_X:
            pygame.draw.rect(tela, cor_quadradinho2, (pos_x2, mana_y, largura_quadradinho, 50))
        pygame.draw.rect(tela, cor_contorno2, (pos_x2, mana_y, largura_quadradinho, 50), 1)
#---------------------------------
rodando=True
ninguem_ganhou=True
Ganhador=None

tabuleiro=[[None]*5 for _ in range(5)]
modo_poder = None
usos_fogo = {"3x3": True, "bloqueio": True}
usos_agua = {"tsunami": True, "armadilha": True}

relogio = pygame.time.Clock()
while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
        if ninguem_ganhou:
            if Ganhador is not None:
                placarCSV.registrar_vitoria(Ganhador)
                if Ganhador == "empate":
                    print("Empate")
                    ninguem_ganhou = False
                if Ganhador == "X" or Ganhador == "O":
                    print(f"Vencedor: {Ganhador}")
                    ninguem_ganhou = False
            if event.type == pygame.KEYDOWN:
                if Jogador_atual == "X":
                    if event.key == pygame.K_1 and mana_X >= custo_skill_fogo1:
                        modo_poder = "3x3"
                        print("X ativou Fogo 3x3!")
                    elif event.key == pygame.K_2 and mana_X >= custo_skill_fogo2:
                        modo_poder = "bloqueio"
                        print("X ativou Bloqueio de Fogo!")
                    elif event.key == pygame.K_ESCAPE:
                        modo_poder = None
                if Jogador_atual == "O":
                    if event.key == pygame.K_1 and mana_O >= custo_skill_agua1:
                        modo_poder = "tsunami"
                        print("O ativou o Tsunami!")
                    elif event.key == pygame.K_2 and mana_O >= custo_skill_agua2:
                        modo_poder = "armadilha"
                        print("O ativou a Armadilha!")
                    elif event.key == pygame.K_ESCAPE:
                        modo_poder = None
            if event.type == pygame.MOUSEBUTTONDOWN:
                posi_x, posi_y = pygame.mouse.get_pos()
                casa = casa_clicada(posi_x, posi_y)
                if casa:
                    linha, coluna = casa
                    print(f"casa clicada: linha {linha}, coluna {coluna}")

                    if tabuleiro[linha][coluna] is None and poderesFOGO.matriz_fogo[linha][coluna] == 0:
                        if Jogador_atual == "X" and modo_poder == "bloqueio":
                            poderesFOGO.queimar_casa_temporaria(tabuleiro, linha, coluna)
                            usos_fogo["bloqueio"] = False
                            mana_X = mana_X - custo_skill_fogo2
                            modo_poder = None
                    if Jogador_atual == "X" and modo_poder == "3x3":
                        poderesFOGO.queimar_3x3(tabuleiro, linha, coluna)
                        usos_fogo["3x3"] = False
                        mana_X = mana_X - custo_skill_fogo1
                        modo_poder = None
                    elif Jogador_atual == "O" and modo_poder == "tsunami":
                        poderesAGUA.iniciar_tsunami(linha, coluna)
                        usos_agua["tsunami"] = False
                        mana_O = mana_O - custo_skill_agua1
                        modo_poder = None
                    elif Jogador_atual == "O" and modo_poder == "armadilha":
                        poderesAGUA.colocar_armadilha(linha, coluna)
                        usos_agua["armadilha"] = False
                        mana_O = mana_O - custo_skill_agua2
                        modo_poder = None
                        Jogador_atual = "X"
                    else:
                        if tabuleiro[linha][coluna] is None and poderesFOGO.matriz_fogo[linha][coluna] == 0:
                            salvar_jogada(linha, coluna, Jogador_atual)
                            if Jogador_atual == "X":
                                poderesAGUA.verificar_armadilha(linha, coluna)
                            if Jogador_atual == "X":
                               if mana_X < 6:
                                   jogadas_X += 1
                                   if jogadas_X == 2:
                                       mana_X = min(mana_X + 3, 6)
                                   if jogadas_X == 4:
                                       mana_X = 6
                                   if mana_X == 6:
                                       jogadas_X = 0
                            else:
                                if mana_O < 6:
                                    jogadas_O += 1
                                    if jogadas_O == 2:
                                        mana_O = min(mana_O + 3, 6)
                                    if jogadas_O == 4:
                                        mana_O = 6
                                    if mana_O == 6:
                                        jogadas_O = 0
                            poderesFOGO.atualizar_fogo()
                            modo_poder = None
                            if Jogador_atual == "X":
                                Jogador_atual = "O"
                            else:
                                Jogador_atual = "X"
                            print(f"tabuleiro: {tabuleiro}")
        if ninguem_ganhou==False:
            if event.type == pygame.MOUSEBUTTONDOWN:
                posi_x, posi_y = pygame.mouse.get_pos()
                if Ganhador is not None:
                    botao_reiniciar = pygame.Rect(600, 460, 180, 50)
                    botao_sair = pygame.Rect(820, 460, 180, 50)
                    if botao_reiniciar.collidepoint(posi_x, posi_y):
                        tabuleiro = [[None] * 5 for _ in range(5)]
                        Ganhador = None
                        ninguem_ganhou = True
                        Jogador_atual = "X"
                        mana_X = 6
                        mana_O = 6
                        usos_fogo = {"3x3": True, "bloqueio": True}
                        modo_poder = None
                    elif botao_sair.collidepoint(posi_x, posi_y):
                        rodando = False

    if Ganhador is None:
        Ganhador = tabuleiro_cheio()
    if Ganhador is None:
        Ganhador = verificar_vencedor()
    desenhar_tabuleiro()
    poderesFOGO.desenhar_fogo(tela, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_DA_CASA)
    poderesAGUA.atualizar_tsunami(tabuleiro)
    poderesAGUA.atualizar_armadilha(tabuleiro)
    desenhar_jogadas_salvas()
    poderesAGUA.desenhar_tsunami(tela, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_DA_CASA)
    poderesAGUA.desenhar_armadilha(tela, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_DA_CASA)
    desenhar_mana()
    if Ganhador is not None:
        desenhar_caixa_dos_botoes()
        desenhar_reiniciar_e_sair()
    interface_dos_texto()
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_TAB]:
        placarCSV.desenhar_placar_tab(tela)
    pygame.display.flip()
    relogio.tick(60)
pygame.quit()
sys.exit()
