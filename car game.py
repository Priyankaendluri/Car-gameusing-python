import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 480, 640
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Car Racing Game")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Player car
car_width, car_height = 50, 100
car_x = WIDTH // 2 - car_width // 2
car_y = HEIGHT - car_height - 10
car_speed = 5

# Enemy cars
enemy_width, enemy_height = 50, 100
enemy_list = []
enemy_speed = 5

def create_enemy():
    x = random.randint(0, WIDTH - enemy_width)
    y = -enemy_height
    return pygame.Rect(x, y, enemy_width, enemy_height)

def draw_text(text, x, y, size=30, color=WHITE):
    font = pygame.font.SysFont(None, size)
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

def main():
    global car_x, car_y, enemy_speed

    player = pygame.Rect(car_x, car_y, car_width, car_height)
    enemies = [create_enemy() for _ in range(3)]
    score = 0
    running = True

    while running:
        clock.tick(60)
        screen.fill(GRAY)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0:
            player.move_ip(-car_speed, 0)
        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.move_ip(car_speed, 0)

        # Move enemies
        for enemy in enemies:
            enemy.move_ip(0, enemy_speed)
            if enemy.top > HEIGHT:
                enemy.x = random.randint(0, WIDTH - enemy_width)
                enemy.y = -enemy_height
                score += 1
                # Gradually increase difficulty
                if score % 10 == 0:
                    enemy_speed += 0.5

            # Collision detection
            if player.colliderect(enemy):
                draw_text("Game Over!", WIDTH//2 - 80, HEIGHT//2 - 30, 50, RED)
                pygame.display.update()
                pygame.time.wait(3000)
                running = False

        # Draw player and enemies
        pygame.draw.rect(screen, GREEN, player)
        for enemy in enemies:
            pygame.draw.rect(screen, RED, enemy)

        draw_text(f"Score: {score}", 10, 10)

        pygame.display.update()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

