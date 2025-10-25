import pygame
import math
import random

pygame.init()

# --- FULLSCREEN MODE ---
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("The Neural Bloom")

# --- CYBER DEEP COLORS ---
DEEP_BLUE = (5, 10, 25)
NEON_BLUE = (0, 255, 255)
NEON_PINK = (255, 80, 200)
PURPLE = (140, 0, 255)
SOFT_WHITE = (240, 240, 255)
SIGNAL_COLOR = (255, 255, 150)

font = pygame.font.SysFont("consolas", 24)

# Neural structure
center = (WIDTH // 2, HEIGHT // 2)
layers = [
    6,  # input
    8,  # hidden
    5   # output
]

# Generate neuron positions
def get_layer_positions(layer_count, radius, y_shift):
    positions = []
    for i in range(layer_count):
        angle = i * (2 * math.pi / layer_count)
        x = center[0] + math.cos(angle) * radius
        y = center[1] + math.sin(angle) * radius + y_shift
        positions.append((x, y))
    return positions

layer_positions = [
    get_layer_positions(layers[0], 180, -200),
    get_layer_positions(layers[1], 250, 0),
    get_layer_positions(layers[2], 320, 200)
]

signals = []

def draw_neuron(pos, color, size=10, glow=False):
    pygame.draw.circle(screen, color, pos, size)
    if glow:
        for r in range(20, 50, 6):
            alpha = max(10, 180 - r * 3)
            glow_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (*color, alpha), pos, r)
            screen.blit(glow_surface, (0, 0))

def draw_connection(a, b, color):
    pygame.draw.line(screen, color, a, b, 1)

running = True
clock = pygame.time.Clock()

while running:
    screen.fill(DEEP_BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            start_layer = random.choice(layer_positions[0])
            signals.append({
                "pos": start_layer,
                "target_index": 1,
                "strength": random.uniform(0.5, 1.0)
            })

    # Draw connections (glow)
    for i in range(len(layer_positions) - 1):
        for a in layer_positions[i]:
            for b in layer_positions[i + 1]:
                draw_connection(a, b, (40, 40, 90))

    # Animate signals
    new_signals = []
    for sig in signals:
        i = sig["target_index"]
        if i < len(layer_positions):
            target = random.choice(layer_positions[i])
            pygame.draw.line(screen, SIGNAL_COLOR, sig["pos"], target, 2)
            draw_neuron(target, NEON_PINK, 10, True)
            sig["pos"] = target
            sig["target_index"] += 1
            if sig["target_index"] < len(layer_positions):
                new_signals.append(sig)
    signals = new_signals

    # Draw neurons
    for layer in layer_positions:
        for neuron in layer:
            draw_neuron(neuron, NEON_BLUE, 8)

    # Title and label
    title = font.render("The Neural Bloom", True, SOFT_WHITE)
    screen.blit(title, (WIDTH // 2 - 220, HEIGHT - 60))
    subtitle = font.render("Forward Signal Flow →", True, NEON_PINK)
    screen.blit(subtitle, (WIDTH // 2 - 130, HEIGHT - 35))

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
