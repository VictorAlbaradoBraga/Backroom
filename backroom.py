import pygame
import random
import math
from pygame.locals import *

# Inicialização
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Backrooms Simulator 2D")
clock = pygame.time.Clock()

# Cores
YELLOW_WALL = (214, 207, 71)
LIGHT_YELLOW = (224, 217, 81)
DARK_YELLOW = (194, 187, 51)
FLOOR_COLOR = (180, 180, 180)

# Jogador
player_x, player_y = 400, 300
player_angle = 0
player_speed = 3

# Geração do mapa
def generate_map(width, height):
    return [[1 if x % 10 == 0 or y % 10 == 0 else 0 
             for x in range(width)] 
            for y in range(height)]

map_width, map_height = 100, 100
game_map = generate_map(map_width, map_height)

# Função de renderização (raycasting simplificado)
def render():
    screen.fill((0, 0, 0))  # Fundo preto
    
    # Desenhar chão
    pygame.draw.rect(screen, FLOOR_COLOR, (0, HEIGHT//2, WIDTH, HEIGHT//2))
    
    # Raycasting
    for ray in range(0, WIDTH, 2):
        ray_angle = (player_angle - 30) + (ray / WIDTH) * 60
        ray_x, ray_y = player_x, player_y
        sin, cos = math.sin(math.radians(ray_angle)), math.cos(math.radians(ray_angle))
        
        wall_distance = 0
        hit_wall = False
        
        while not hit_wall and wall_distance < 20:
            wall_distance += 0.1
            ray_x = player_x + cos * wall_distance * 10
            ray_y = player_y + sin * wall_distance * 10
            
            if 0 <= int(ray_x//10) < map_width and 0 <= int(ray_y//10) < map_height:
                if game_map[int(ray_y//10)][int(ray_x//10)] == 1:
                    hit_wall = True
        
        if hit_wall:
            # Corrigir distorção
            wall_distance *= math.cos(math.radians(ray_angle - player_angle))
            
            # Altura da parede
            wall_height = min(int(10000 / (wall_distance + 0.0001)), HEIGHT)
            
            # Cor baseada na distância
            color_intensity = max(50, 255 - wall_distance * 10)
            wall_color = (
                max(YELLOW_WALL[0] * color_intensity // 255, DARK_YELLOW[0]),
                max(YELLOW_WALL[1] * color_intensity // 255, DARK_YELLOW[1]),
                max(YELLOW_WALL[2] * color_intensity // 255, DARK_YELLOW[2])
            )
            
            pygame.draw.line(
                screen, wall_color,
                (ray, HEIGHT//2 - wall_height//2),
                (ray, HEIGHT//2 + wall_height//2),
                2
            )

# Loop principal
running = True
mouse_locked = False

while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        elif event.type == MOUSEBUTTONDOWN:
            pygame.mouse.set_visible(False)
            pygame.event.set_grab(True)
            mouse_locked = True
        elif event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                pygame.mouse.set_visible(True)
                pygame.event.set_grab(False)
                mouse_locked = False
    
    if mouse_locked:
        # Movimento do mouse
        mouse_rel = pygame.mouse.get_rel()
        player_angle += mouse_rel[0] * 0.1
        
        # Movimento do jogador
        keys = pygame.key.get_pressed()
        if keys[K_w]:
            player_x += math.cos(math.radians(player_angle)) * player_speed
            player_y += math.sin(math.radians(player_angle)) * player_speed
        if keys[K_s]:
            player_x -= math.cos(math.radians(player_angle)) * player_speed
            player_y -= math.sin(math.radians(player_angle)) * player_speed
        if keys[K_a]:
            player_x += math.cos(math.radians(player_angle - 90)) * player_speed
            player_y += math.sin(math.radians(player_angle - 90)) * player_speed
        if keys[K_d]:
            player_x += math.cos(math.radians(player_angle + 90)) * player_speed
            player_y += math.sin(math.radians(player_angle + 90)) * player_speed
    
    render()
    
    # Instruções
    if not mouse_locked:
        font = pygame.font.SysFont('Arial', 24)
        text = font.render("Clique para começar - WASD para mover - Mouse para olhar", True, (255, 255, 255))
        screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2))
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()