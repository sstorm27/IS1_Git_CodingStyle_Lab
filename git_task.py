import pygame
import random

# Dimensiuni ecran și grilă
LATIME_ECRAN = 500
INALTIME_ECRAN = 500
NUMAR_COLOANE = 10
NUMAR_RANDURI = 10
DIMENSIUNE_CELULA = 50
INTERVAL_REGENERARE = 5000  # milisecunde


def genereaza_grila_culori():
    """Generează o grilă 10x10 cu culori RGB aleatorii."""
    grila = [
        [
            (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            for _ in range(NUMAR_COLOANE)
        ]
        for _ in range(NUMAR_RANDURI)
    ]
    return grila


def deseneaza_grila(suprafata, grila):
    """Desenează grila de culori pe suprafața dată."""
    suprafata.fill((0, 0, 0))
    for rand in range(NUMAR_RANDURI):
        for coloana in range(NUMAR_COLOANE):
            culoare = grila[rand][coloana]
            dreptunghi = (
                coloana * DIMENSIUNE_CELULA,
                rand * DIMENSIUNE_CELULA,
                DIMENSIUNE_CELULA,
                DIMENSIUNE_CELULA,
            )
            pygame.draw.rect(suprafata, culoare, dreptunghi)


def ruleaza_aplicatie():
    """Bucla principală a aplicației pygame."""
    pygame.init()
    suprafata = pygame.display.set_mode((LATIME_ECRAN, INALTIME_ECRAN))
    pygame.display.set_caption("Procedural Color Grid")

    grila_curenta = genereaza_grila_culori()
    timp_ultima_regenerare = pygame.time.get_ticks()
    ruleaza = True

    while ruleaza:
        # Tratează evenimentele
        for eveniment in pygame.event.get():
            if eveniment.type == pygame.QUIT:
                ruleaza = False
            if eveniment.type == pygame.KEYDOWN and eveniment.key == pygame.K_SPACE:
                grila_curenta = genereaza_grila_culori()
                timp_ultima_regenerare = pygame.time.get_ticks()

        # Regenerare automată la fiecare 5 secunde
        timp_curent = pygame.time.get_ticks()
        if timp_curent - timp_ultima_regenerare >= INTERVAL_REGENERARE:
            grila_curenta = genereaza_grila_culori()
            timp_ultima_regenerare = timp_curent

        # Desenează și actualizează ecranul
        deseneaza_grila(suprafata, grila_curenta)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    ruleaza_aplicatie()