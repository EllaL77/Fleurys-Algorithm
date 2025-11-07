import pygame
import fleurys
pygame.init()

G = {
    "A": ["B", "C"],
    "B": ["A", "C", "D", "E"],
    "C": ["A", "B"],
    "D": ["B", "E"],
    "E": ["B", "D"]
}

coord = {
    "A": {"B": (154.6, 226), "C": (257.4, 168.5)},
    "B": {"A": (238, 157.4), "C": (135.1, 274.6), "D": (156.4, 265.6), "E": (164, 246.2)},
    "C": {"B": (170.6, 365.4), "A": (207.9, 366.2)},
    "D": {"B": (304.3, 365.4), "E": (341.3, 364.7)},
    "E": {"D": (370.7, 274.6), "B": (351.5, 245.4)}
}

# starting background
screen = pygame.display.set_mode([800, 600])
pygame.display.set_caption("Fleury’s Algorithm")

bg = pygame.image.load("graph_bg.png")
font = pygame.font.Font(None, 28)

red = (255, 0, 0)
green = (0, 255, 0)
white = (255, 255, 255)
black = (0,0,0)

screen.blit(bg, (0, 0))
def draw_graph(G):

    for v in G:
        for w in G[v]:
            pygame.draw.line(screen, black, coord[v][w], coord[w][v], 3)
    pygame.display.flip()

def record_path(path):
    title = font.render("Current Path:", True, (0, 0, 0))
    screen.blit(title, (586.3, 190))
    path_lines = []
    # Split text
    y = 220
    for i, node in enumerate(path):
        surf = font.render(node, True, (0, 0, 0))
        screen.blit(surf, (586, y + i * 30))
    pygame.display.flip()

# initial draw
draw_graph(G)
title = font.render("Current Path:", True, (0, 0, 0))
screen.blit(title, (586.3, 190))

steps = fleurys.fleury(G)

step_index = 0
running = True
paused = True
path = ['A']

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # show next step when any key is pressed
        elif event.type == pygame.KEYDOWN:
            paused = False

    if not paused and step_index < len(steps):
        step = steps[step_index]
        step_index += 1
        paused = True

        # show decision making
        if step == "breaker":
            draw_graph(G)
        else:
            (v, w), is_bridge, is_removed = step

            # highlight edge red/green depending on bridge status
            if is_bridge:
                color = red
            else:
                color = green
            pygame.draw.line(screen, color, coord[v][w], coord[w][v], 3)
            pygame.display.flip()

            # if edge is removed, overdraw in white and update G
            if is_removed:
                pygame.time.wait(400)
                pygame.draw.line(screen, white, coord[v][w], coord[w][v], 3)
                if w in G[v]:
                    G[v].remove(w)
                if v in G[w]:
                    G[w].remove(v)
                 # update path
                if not path or path[-1] != v:
                    path.append(v)
                else:
                    path.append(w)
                record_path(path)
                pygame.display.flip()

pygame.quit()














# running window
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()

# display decisions

for step in steps:
    color = (0,0,0)
    if step == "breaker":
        draw_graph(G)
    else:
        v, w = step[0]
        # is_bridge
        if step[1]:
            color = red
        else:
            color = green
        pygame.draw.line(screen, color, coord[v][w], coord[w][v], 3)
        # is_removed
        if step[2]:
            pygame.draw.line(screen, white, coord[v][w], coord[w][v], 3)
            G[v].remove(w)
            G[w].remove(v)
