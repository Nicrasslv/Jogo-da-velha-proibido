import pygame
import sys
import poderesFOGO 
import poderesAGUA 
import placarCSV
import tabfun
import tabvis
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
                casa = tabfun.casa_clicada(posi_x, posi_y, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_TAB, TAMANHO_DA_CASA)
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
                            tabfun.salvar_jogada(linha, coluna, Jogador_atual, tabuleiro)
                            if Jogador_atual == "X":
                                poderesAGUA.verificar_armadilha(linha, coluna)
                            if Jogador_atual == "X":
                               if mana_X < 6:
                                   jogadas_X += 1
                                   if jogadas_X == 2:
                                        mana_X += 1
                                        jogadas_X = 0
                            else:
                                if mana_O < 6:
                                    jogadas_O += 1
                                    if jogadas_O == 2:
                                        mana_O += 1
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
        Ganhador = tabfun.tabuleiro_cheio(tabuleiro, LINHAS)
    if Ganhador is None:
        Ganhador = tabfun.verificar_vencedor(LINHAS, tabuleiro)
    tabvis.desenhar_tabuleiro(BRANCO, CINZA, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_TAB, TAMANHO_DA_CASA, tela, LINHAS)
    poderesFOGO.desenhar_fogo(tela, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_DA_CASA)
    poderesAGUA.atualizar_tsunami(tabuleiro)
    poderesAGUA.atualizar_armadilha(tabuleiro)
    tabvis.desenhar_jogadas_salvas(LINHAS, tabuleiro)
    poderesAGUA.desenhar_tsunami(tela, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_DA_CASA)
    poderesAGUA.desenhar_armadilha(tela, MARGEM_LARGURA, MARGEM_ALTURA, TAMANHO_DA_CASA)
    desenhar_mana()
    if Ganhador is not None:
        tabvis.desenhar_caixa_dos_botoes()
        tabvis.desenhar_reiniciar_e_sair(Ganhador)
    tabvis.interface_dos_texto(AZUL_CLARO, VERMELHO_CLARO, PRETO, tela)
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_TAB]:
        placarCSV.desenhar_placar_tab(tela)
    pygame.display.flip()
    relogio.tick(60)
pygame.quit()
sys.exit()
