import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))

running = True

print("Hold a key (ESC to quit)")
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                print("UP pressed")
                last_key_pressed = pygame.key.name(event.key)
                continue
            if event.key == pygame.K_DOWN:
                print("DOWN pressed")
                last_key_pressed = pygame.key.name(event.key)
                continue
            if event.key == pygame.K_LEFT:
                print("LEFT pressed")
                last_key_pressed = pygame.key.name(event.key)
                continue
            if event.key == pygame.K_RIGHT:
                print("RIGHT pressed")
                last_key_pressed = pygame.key.name(event.key)
                continue

    keys = pygame.key.get_pressed()
    n_key_held = 0
    if keys[pygame.K_UP]:
        print("UP held")
        n_key_held += 1
    if keys[pygame.K_DOWN]:
        print("DOWN held")
        n_key_held += 1
    if keys[pygame.K_LEFT]:
        print("LEFT held")
        n_key_held += 1
    if keys[pygame.K_RIGHT]:
        print("RIGHT held")
        n_key_held += 1

    if n_key_held > 1:
        print("Last key pressed: ", last_key_pressed)

    if keys[pygame.K_ESCAPE]:
        running = False

    dt = clock.tick(60) / 1000


pygame.quit()
