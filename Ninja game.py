import pygame
import math
import random

# --- 1. Setup ---
pygame.init()
WIDTH, HEIGHT = 720, 1280
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 50)

# Colors
BLACK, WHITE, RED = (10, 10, 10), (255, 255, 255), (200, 30, 30)
SKY_BLUE = (135, 206, 235)  # Classic Sky Color
GRASS_GREEN = (34, 139, 34) # Darker Forest Green
LIGHT_GREEN = (50, 205, 50) # Bright Lime Green for top of grass
GOLD = (255, 215, 0)

# --- 2. Ninja Drawing Function ---
def draw_humanoid(surf, x, y, color, is_attacking, frame):
    # Head & Mask
    pygame.draw.rect(surf, color, (x+15, y-35, 30, 30)) 
    pygame.draw.rect(surf, (255, 200, 150), (x+15, y-25, 30, 10)) # Face
    
    # Body
    pygame.draw.rect(surf, color, (x+10, y-5, 40, 60))
    
    # Legs (Simple walking animation)
    walk_offset = math.sin(frame * 0.2) * 10
    pygame.draw.rect(surf, color, (x+10 + walk_offset, y+55, 15, 35))
    pygame.draw.rect(surf, color, (x+35 - walk_offset, y+55, 15, 35))

    # Katana Swing Logic
    if is_attacking > 0:
        angle = (is_attacking / 15) * math.pi 
        sword_x = x + 50 + math.cos(angle) * 60
        sword_y = y + 20 + math.sin(angle) * 60
        pygame.draw.line(surf, (220, 220, 220), (x+40, y+20), (sword_x, sword_y), 6)
    else:
        # Sword on back
        pygame.draw.line(surf, (80, 80, 80), (x+10, y+40), (x-10, y-10), 4)

# --- 3. Game Variables ---
GROUND_Y = 850
p_pos = [100, GROUND_Y]
e_pos = [WIDTH + 100, GROUND_Y]
p_vel_y = 0
is_jumping = False
attack_timer = 0
score = 0
game_active = True
frame_count = 0

# --- 4. Main Loop ---
running = True
while running:
    # Set the Background to Sky Blue
    screen.fill(SKY_BLUE)
    frame_count += 1
    
    mouse_pos = pygame.mouse.get_pos()
    clicked = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
        if event.type == pygame.MOUSEBUTTONDOWN: clicked = True

    if game_active:
        # --- DRAW ENVIRONMENT ---
        # Main Grass
        pygame.draw.rect(screen, GRASS_GREEN, (0, 940, WIDTH, 340))
        # Light Green Grass Edge (The "Surface")
        pygame.draw.rect(screen, LIGHT_GREEN, (0, 940, WIDTH, 15))

        # --- UI BUTTONS ---
        jump_btn = pygame.Rect(50, 1050, 280, 150)
        hit_btn = pygame.Rect(390, 1050, 280, 150)
        
        # Darker buttons so they show up on green
        pygame.draw.rect(screen, (30, 30, 100), jump_btn, border_radius=20)
        pygame.draw.rect(screen, (120, 20, 20), hit_btn, border_radius=20)
        
        screen.blit(font.render("JUMP", True, WHITE), (130, 1100))
        screen.blit(font.render("HIT", True, WHITE), (490, 1100))

        # Button Logic
        if clicked:
            if jump_btn.collidepoint(mouse_pos) and not is_jumping:
                p_vel_y = -30
                is_jumping = True
            if hit_btn.collidepoint(mouse_pos):
                attack_timer = 15 

        # Physics
        p_pos[1] += p_vel_y
        p_vel_y += 2 
        if p_pos[1] >= GROUND_Y:
            p_pos[1] = GROUND_Y
            is_jumping = False
            
        e_pos[0] -= 7 + (score * 0.5)
        if e_pos[0] < -100: 
            e_pos[0] = WIDTH + 100

        # Combat
        if attack_timer > 0:
            if abs(p_pos[0] - e_pos[0]) < 130 and abs(p_pos[1] - e_pos[1]) < 100:
                score += 1
                e_pos[0] = WIDTH + random.randint(100, 500)
            attack_timer -= 1
        
        # Hit detection
        if abs(p_pos[0] - e_pos[0]) < 50 and abs(p_pos[1] - e_pos[1]) < 50:
            game_active = False

        # Drawing Ninjas
        draw_humanoid(screen, p_pos[0], p_pos[1], BLACK, attack_timer, frame_count)
        draw_humanoid(screen, e_pos[0], e_pos[1], RED, 0, frame_count)
        
        # Score
        score_txt = font.render(f"Kills: {score}", True, BLACK) # Black text for light sky
        screen.blit(score_txt, (50, 50))

    else:
        # Game Over Screen
        pygame.draw.rect(screen, (0,0,0, 150), (100, 400, 520, 300)) # Dark overlay
        screen.blit(font.render("MISSION FAILED", True, RED), (WIDTH//2-180, 450))
        screen.blit(font.render(f"Final Score: {score}", True, WHITE), (WIDTH//2-140, 530))
        screen.blit(font.render("Tap to Retry", True, GOLD), (WIDTH//2-110, 610))
        if clicked:
            score = 0
            e_pos[0] = WIDTH + 100
            game_active = True

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
