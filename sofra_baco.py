#bibliotecas importadas#
import os 
import time
from threading import Thread
import pygame
from colorama import Fore, init
#/////////////////////////////#

init(autoreset=True)

os.system('cls' if os.name == 'nt' else 'clear')
#titulo da msuica#
print(Fore.BLUE+ "Que Eu Sofra - BACO EXU DO BLUES\n"),
#////////////////#

#letra da musica mais a minutagem de quanto é a diferença de uma frase pra outra#
letra_tempo = [
    ("", 1.0),
    ("\nÀs vezes, sinto que\n", 0.8 ) ,
    ("minha grandeza te assusta\n", 2.4),###
    ("Só isso explica \n", 3.7), 
    ("porque você tenta me diminuir\n", 2.0),
    ("\nEu sei do que eu preciso\n", 2.2),
    ("Preciso parar de\n", 1.0),#
    ("criar motivo pra ficar\n", 1.8),###
    ("\nEntender por que\n", 1.7), 
    ("é tão familiar\n", 1.3),###
    ("Me apegar a um lugar\n", 1.4),###S
    ("que eu não sou bem-vindo\n", 1.4),###
    ("\n...", 2.0)
]
#//////////////////////////////////////////////////////////////////////////////////# 

# definição da minutagem da musica #
INICIO = 65   
FIM = 93
DURACAO = FIM - INICIO
#////////////////////////////////////#

def tocar_trecho():
    pygame.mixer.init()
    pygame.mixer.music.load("Que Eu Sofra.mp3")
    pygame.mixer.music.play(start=INICIO)
    inicio_tempo = time.time()
    while pygame.mixer.music.get_busy():
        if time.time() - inicio_tempo >= DURACAO:
            pygame.mixer.music.stop()
            break
        time.sleep(0.1)

Thread(target=tocar_trecho).start()

# mostar o texto #
for verso, duracao in letra_tempo:
    for char in verso:
        print(Fore.BLUE + char, end="", flush=True)
        time.sleep(0.02)
    time.sleep(duracao)

pygame.mixer.music.stop()
#///////////////#

# print(Fore.BLUE + "\n\n--- Fim do trecho ---")
