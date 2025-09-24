import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
BALL_SIZE = 12
PADDLE_WIDTH, PADDLE_HEIGHT = 120, 15
PADDLE_SPEED = 8
BALL_SPEED = 6

# Colors
BLACK = (10, 10, 20)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
YELLOW = (255, 255, 100)
RED = (255, 100, 100)
GREEN = (100, 255, 100)

class PingPongGame:
    def init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Ping Pong")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 72)
        self.reset_game()
        
    def reset_game(self):
        # Paddle
        self.paddle_x = WIDTH // 2 - PADDLE_WIDTH // 2
        self.paddle_y = HEIGHT - 50
        
        # Ball
        self.ball_x = WIDTH // 2
        self.ball_y = HEIGHT // 2
        angle = random.uniform(-math.pi/4, math.pi/4)
        self.ball_dx = BALL_SPEED * math.cos(angle)
        self.ball_dy = -BALL_SPEED
        
        # Game state
        self.score = 0
        self.game_over = False
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN and self.game_over:
                if event.key == pygame.K_SPACE:
                    self.reset_game()
                elif event.key == pygame.K_ESCAPE:
                    return False
        retn True
        
    def update_paddle(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.paddle_x > 0:
            self.paddle_x -= PADDLE_SPEED
        if keys[pygame.K_RIGHT] and self.paddle_x < WIDTH - PADDLE_WIDTH:
            self.paddle_x += PADDLE_SPEED
            
    def update_ball(self):
        if self.game_over:
            return
            
        self.ball_x += self.ball_dx
        self.ball_y += self.ball_dy
        
        # Wall bounces
        if self.ball_x <= BALL_SIZE or self.ball_x >= WIDTH - BALL_SIZE:
            self.ball_dx = -self.ball_dx
        if self.ball_y <= BALL_SIZE:
            self.ball_dy = -self.ball_dy
            
        # Paddle collision
        if (self.ball_y + BALL_SIZE >= self.paddle_y and
            self.ball_x >= self.paddle_x and
            self.ball_x <= self.paddle_x + PADDLE_WIDTH and
            self.ball_dy > 0):
            
            # Angle based on hit position
            hit_pos = (self.ball_x - self.paddle_x - PADDLE_WIDTH/2) / (PADDLE_WIDTH/2)
            angle = hit_pos * math.pi/3
            speed = math.sqrt(self.ball_dx**2 + self.ball_dy**2)
            self.ball_dx = speed * math.sin(angle)
            self.ball_dy = -abs(speed * math.cos(angle))
            self.score += 10
            
        # Game over
        if self.ball_y > HEIGHT:
            self.game_over = True
            
    def draw_glow_rect(self, x, y, w, h, color, glow_size=3):
        # Draw glow effect
        for i in range(glow_size):
            alpha = 100 - i * 30
            glow_color = (*color, alpha)
            glow_surf = pygame.Surface((w + i*2, h + i*2), pygame.SRCALPHA)
            glow_surf.fill(glow_color)
            self.screen.blit(glow_surf, (x - i, y - i))
            
    def draw_glow_circle(self, x, y, radius, color, glow_size=5):
        # Draw glow effect for circle
        for i in range(glow_size):
            alpha = 150 - i * 25
            glow_color = (*color, alpha)
            glow_surf = pygame.Surface((radius*2 + i*2, radius*2 + i*2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, glow_color, (radius + i, radius + i), radius + i)
            self.screen.blit(glow_surf, (x - radius - i, y - radius - i))
            
    def draw(self):
        # Background with gradient effect
        for y in range(HEIGHT):
            color_val = int(10 + (y / HEIGHT) * 20)
            color = (color_val, color_val, color_val + 10)
            pygame.draw.line(self.screen, color, (0, y), (WIDTH, y))
            
        # Paddle with glow
        self.draw_glow_rect(self.paddle_x, self.paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT, CYAN[:3])
        pygame.draw.rect(self.screen, CYAN, (self.paddle_x, self.paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT))
        
        # Ball with glow
        self.draw_glow_circle(int(self.ball_x), int(self.ball_y), BALL_SIZE, YELLOW[:3])
        pygame.draw.circle(self.screen, WHITE, (int(self.ball_x), int(self.ball_y)), BALL_SIZE)
        pygame.draw.circle(self.screen, YELLOW, (int(self.ball_x), int(self.ball_y)), BALL_SIZE, 3)
        
        # Score
        score_text = self.font.render(f"SCORE: {self.score}", True, CYAN)
        self.screen.blit(score_text, (20, 20))
        
        # Game over screen
        if self.game_over
            # Semi-transparent overlay
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0))
            
            # Game over text
            game_over_text = self.big_font.render("GAME OVER", True, RED)
            final_score_text = self.font.render(f"Final Score: {self.score}", True, WHITE)
            restart_text = self.font.render("Press SPACE to play again", True, GREEN)
            quit_text = self.font.render("Press ESC to quit", True, WHITE)
            
            # Center the text
            self.screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 100))
            self.screen.blit(final_score_text, (WIDTH//2 - final_score_text.get_width()//2, HEIGHT//2 - 40))
            self.screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 20))
            self.screen.blit(quit_text, (WIDTH//2 - quit_text.get_width()//2, HEIGHT//2 + 60))
            
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update_paddle()
            self.update_ball()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)
            
        pygame.quit()

if __name__ == "__main__":
    game = PingPongGame()
    game.run()