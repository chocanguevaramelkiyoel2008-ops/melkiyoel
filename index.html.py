import pygame
import math

# Inicializar pygame
pygame.init()

# Configuración de pantalla
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Corazón que late ❤️")

clock = pygame.time.Clock()

# Colores
RED = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Fuente base
base_font_size = 48
font_name = "Arial"

# Función para dibujar corazón
def draw_heart(surface, scale):
    points = []
    for t in range(0, 360, 1):
        angle = math.radians(t)
        x = 16 * math.sin(angle)**3
        y = 13 * math.cos(angle) - 5 * math.cos(2*angle) - 2 * math.cos(3*angle) - math.cos(4*angle)
        points.append((WIDTH//2 + int(x*scale), HEIGHT//2 - int(y*scale)))
    pygame.draw.polygon(surface, RED, points)

# Loop principal
running = True
scale = 10
direction = 1

while running:
    screen.fill(BLACK)

    # Animación de latido del corazón
    draw_heart(screen, scale)
    scale += direction * 0.2
    if scale > 15 or scale < 10:
        direction *= -1

    # Animación del texto al ritmo del corazón
    text_size = int(base_font_size + (scale - 10) * 2)
    # Crear fuente solo con tamaño dinámico
    font = pygame.font.SysFont(font_name, text_size, bold=True)
    text_surface = font.render("Te amo Jade", True, WHITE)
    text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT//2))
    screen.blit(text_surface, text_rect)

    # Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()
    clock.tick(30)

pygame.quit()





