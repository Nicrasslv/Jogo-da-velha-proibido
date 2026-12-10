import csv
import os
import pygame

ARQUIVO_CSV = "placar.csv"

def inicializar_csv():
    if not os.path.exists(ARQUIVO_CSV):
        with open(ARQUIVO_CSV, mode="w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["X", "O"])
            escritor.writerow([0, 0])

def ler_placar():
    inicializar_csv()
    with open(ARQUIVO_CSV, mode="r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            return {"X": int(linha["X"]), "O": int(linha["O"])}
    return {"X": 0, "O": 0}

def registrar_vitoria(ganhador):
    placar = ler_placar()
    if ganhador in placar:
        placar[ganhador] += 1
        with open(ARQUIVO_CSV, mode="w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["X", "O"])
            escritor.writerow([placar["X"], placar["O"]])

def desenhar_placar_tab(tela):
    placar = ler_placar()
    fonte = pygame.font.SysFont(None, 40)

    pygame.draw.rect(tela, (240, 240, 240), (580, 380, 440, 160))
    pygame.draw.rect(tela, (0, 0, 0), (580, 380, 440, 160), 4)

    txt_x = fonte.render(f"X tem {placar['X']} vitorias", True, (255, 0, 0))
    txt_o = fonte.render(f"O tem {placar['O']} vitorias", True, (0, 0, 255))

    tela.blit(txt_x, (650, 415))
    tela.blit(txt_o, (650, 475))