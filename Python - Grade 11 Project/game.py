# importing used libraries
import random
import pgzrun

#setting the tiles images
cell = Actor('border')
cell1 = Actor('floor')
cell2 = Actor('exit')
cell3 = Actor('table')
# setting the menu images
menu_image = Actor('menui')
logo = Actor("logo", (325, 200))
start = Actor("start", (325, 350))
control = Actor("control", (325, 420))
back = Actor("back", (150, 500))
conti = Actor("continue", (500, 500))
# setting the size of the game window by variables
size_w = 13
size_h = 13
# setting the game window size and title
WIDTH = cell.width * size_w
HEIGHT = cell.height * size_h
# setting the game title and FPS
TITLE = "Space Escape"
FPS = 30
# setting the game variables
mode = "menu"
stage = 1
win_status = 0
door_opened = False
escaping = False
escape_timer = 0
current_music = None

# Stage 1 Map
my_map = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 0],
    [0, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3, 1, 0],
    [0, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]
# Stage 2 Map
my_map2 = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 3, 0],
    [0, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 3, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 0],
    [0, 1, 3, 1, 1, 1, 1, 1, 3, 1, 1, 1, 0],
    [0, 1, 3, 1, 1, 1, 1, 1, 3, 1, 1, 1, 0],
    [0, 1, 3, 1, 1, 1, 1, 1, 3, 1, 1, 1, 0],
    [0, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 0],
    [0, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3, 1, 0],
    [0, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3, 1, 0],
    [0, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]
# Stage 3 Map
my_map3 = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 3, 1, 3, 3, 3, 1, 1, 1, 1, 1, 0],
    [0, 1, 3, 1, 1, 1, 1, 3, 1, 1, 1, 1, 0],
    [0, 1, 3, 1, 1, 1, 1, 3, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 3, 3, 3, 1, 0],
    [0, 1, 3, 1, 1, 3, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 3, 1, 1, 3, 1, 1, 1, 1, 3, 1, 0],
    [0, 1, 3, 1, 1, 3, 1, 1, 1, 1, 3, 1, 0],
    [0, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3, 1, 0],
    [0, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]
# Setting the occupied positions list to keep track of occupied tiles
occupied_positions = [(1, 1)]

# Random position generator for cores and enemies
def get_random_position(active_map):
    while True:
        row = random.randint(1, 11)
        col = random.randint(1, 11)

        if active_map[row][col] == 1 and (row, col) not in occupied_positions:
            occupied_positions.append((row, col))
            x = col * cell.width
            y = row * cell.height

            return (x, y)

# Generate stage 1 cores
cores = []
for i in range(3):
    position = get_random_position(my_map)
    core = Actor("core")
    core.topleft = position
    cores.append(core)

# Generate stage 1 enemies
enemies = []
for i in range(7):
    position = get_random_position(my_map)
    enemy = Actor("enemy")
    enemy.topleft = position
    enemy.health = random.randint(10, 20)
    enemy.attack = random.randint(5, 10)
    enemy.bonus = random.randint(0, 2)
    enemies.append(enemy)

# Generate character, hearts, and swords lists
char = Actor('stand')
char.top = cell.height
char.left = cell.width

char.health = 100
char.attack = 5
has_sword = False

hearts = []
swords = []

sign = Actor('sign')

sign.top = 293
sign.left = 580

# Exit position for all stages
exit_x = cell.width * 11
exit_y = cell.height * 6
cell2.topleft = (exit_x, exit_y)

def check_music():
    global current_music
    
    music.set_volume(0.2)
    if mode == "menu":
        if current_music != "background_music":
            music.play("background_music")
            current_music = "background_music"

    elif mode == "game":
        if current_music != "background_music2":
            music.play("background_music2")
            current_music = "background_music2"

    elif mode == "game2":
        if current_music != "background_music3":
            music.play("background_music3")
            current_music = "background_music3"

    elif mode == "game3":
        if current_music != "background_music4":
            music.play("background_music4")
            current_music = "background_music4"

# Drawing stage 1 map
def map_draw():
    for i in range(len(my_map)):
        for j in range(len(my_map[0])):
            if my_map[i][j] == 0:
                cell.left = cell.width * j
                cell.top = cell.height * i
                cell.draw()

            elif my_map[i][j] == 1:
                cell1.left = cell.width * j
                cell1.top = cell.height * i
                cell1.draw()

            elif my_map[i][j] == 2:
                cell2.left = cell.width * j
                cell2.top = cell.height * i
                cell2.draw()

            elif my_map[i][j] == 3:
                cell3.left = cell.width * j
                cell3.top = cell.height * i
                cell3.draw()

# Drawing stage 2 map
def map_draw2():
    for i in range(len(my_map2)):
        for j in range(len(my_map2[0])):
            if my_map2[i][j] == 0:
                cell.left = cell.width * j
                cell.top = cell.height * i
                cell.draw()

            elif my_map2[i][j] == 1:
                cell1.left = cell.width * j
                cell1.top = cell.height * i
                cell1.draw()

            elif my_map2[i][j] == 2:
                cell2.left = cell.width * j
                cell2.top = cell.height * i
                cell2.draw()

            elif my_map2[i][j] == 3:
                cell3.left = cell.width * j
                cell3.top = cell.height * i
                cell3.draw()

# Drawing stage 3 map
def map_draw3():
    for i in range(len(my_map3)):
        for j in range(len(my_map3[0])):
            if my_map3[i][j] == 0:
                cell.left = cell.width * j
                cell.top = cell.height * i
                cell.draw()

            elif my_map3[i][j] == 1:
                cell1.left = cell.width * j
                cell1.top = cell.height * i
                cell1.draw()

            elif my_map3[i][j] == 2:
                cell2.left = cell.width * j
                cell2.top = cell.height * i
                cell2.draw()

            elif my_map3[i][j] == 3:
                cell3.left = cell.width * j
                cell3.top = cell.height * i
                cell3.draw()

# Draw everything
def draw():
    screen.fill("#2f3542")

    if mode == "menu":
        menu_image.draw()
        logo.draw()
        start.draw()
        control.draw()
        screen.draw.text(
            "Made by: Christophorus Danoe",
            center=(WIDTH / 2, HEIGHT - 30),
            color="white",
            fontsize=30
        )

    elif mode == "control":
        back.draw()
        screen.draw.text(
            "Controls:",
            center=(WIDTH / 2, 100),
            color="white",
            fontsize=50
        )
        screen.draw.text(
            "Use the arrow keys or WASD to move your character.",
            center=(WIDTH / 2, 150),
            color="white",
            fontsize=30
        )
        screen.draw.text(
            "Collect cores to open the exit door.",
            center=(WIDTH / 2, 200),
            color="white",
            fontsize=30
        )
        screen.draw.text(
            "Attack enemies and collect hearts to restore health.",
            center=(WIDTH / 2, 250),
            color="white",
            fontsize=30
        )
        screen.draw.text(
            "Collect swords to increase your attack power.",
            center=(WIDTH / 2, 300),
            color="white",
            fontsize=30
        )
        screen.draw.text(
            "Reach the exit door to enter the next stage!",
            center=(WIDTH / 2, 350),
            color="white",
            fontsize=30
        )
        screen.draw.text(
            "Be careful! Higher stages have more enemies.",
            center=(WIDTH / 2, 400),
            color="white",
            fontsize=30
        )

    elif mode == "game":
        map_draw()
        char.draw()
        sign.draw()

        screen.draw.text("HP:", center=(25, 625), color="white", fontsize=40)
        screen.draw.text(str(char.health), center=(75, 625), color="white", fontsize=40)

        screen.draw.text("AP:", center=(375, 625), color="white", fontsize=40)
        screen.draw.text(str(char.attack), center=(425, 625), color="white", fontsize=40)

        for core in cores:
            core.draw()

        for enemy in enemies:
            enemy.draw()

        for heart in hearts:
            heart.draw()

        for sword in swords:
            sword.draw()


    elif mode == "game2":
        map_draw2()
        char.draw()
        sign.draw()

        screen.draw.text("HP:", center=(25, 625), color="white", fontsize=40)
        screen.draw.text(str(char.health), center=(75, 625), color="white", fontsize=40)

        screen.draw.text("AP:", center=(375, 625), color="white", fontsize=40)
        screen.draw.text(str(char.attack), center=(425, 625), color="white", fontsize=40)

        for core in cores:
            core.draw()

        for enemy in enemies:
            enemy.draw()

        for heart in hearts:
            heart.draw()

        for sword in swords:
            sword.draw()

    elif mode == "game3":
        map_draw3()
        char.draw()
        sign.draw()

        screen.draw.text("HP:", center=(25, 625), color="white", fontsize=40)
        screen.draw.text(str(char.health), center=(75, 625), color="white", fontsize=40)

        screen.draw.text("AP:", center=(375, 625), color="white", fontsize=40)
        screen.draw.text(str(char.attack), center=(425, 625), color="white", fontsize=40)

        for core in cores:
            core.draw()

        for enemy in enemies:
            enemy.draw()

        for heart in hearts:
            heart.draw()

        for sword in swords:
            sword.draw()

    elif mode == "end":
        back.draw()

        if win_status == 1:
            screen.draw.text(
                "MISSION COMPLETE!",
                center=(WIDTH / 2, HEIGHT / 2),
                color="white",
                fontsize=50
            )

            # Continue only appears after winning Stage 1
            if stage < 3:
                conti.draw()

        else:

            screen.draw.text(
                "MISSION FAILED!",
                center=(WIDTH / 2, HEIGHT / 2),
                color="white",
                fontsize=50
            )


# Character movement and collision detection
def on_key_down(key):
    if (mode != "game" and mode != "game2" and mode != "game3") or escaping:
        return

    old_x = char.x
    old_y = char.y

    if keyboard.right or keyboard.d:
        char.x += cell.width
        if has_sword:
            char.image = "wsword"
        else:
            char.image = "stand"

    elif keyboard.left or keyboard.a:
        char.x -= cell.width
        if has_sword:
            char.image = "wsword_l"
        else:
            char.image = "left"

    elif keyboard.down or keyboard.s:
        char.y += cell.height

    elif keyboard.up or keyboard.w:
        char.y -= cell.height


    # CHOOSE THE CORRECT MAP
    if mode == "game":
        active_map = my_map
    elif mode == "game2":
        active_map = my_map2
    else:
        active_map = my_map3

    # CHECK THE TILE THE CHARACTER IS ENTERING
    player_col = int(char.left / cell.width)
    player_row = int(char.top / cell.height)


    # PREVENT GOING OUTSIDE THE MAP
    if player_row < 0 or player_row >= len(active_map):
        char.x = old_x
        char.y = old_y
        return

    if player_col < 0 or player_col >= len(active_map[0]):
        char.x = old_x
        char.y = old_y
        return

    tile = active_map[player_row][player_col]

    # ONLY ALLOW MOVEMENT ON FLOOR OR EXIT
    if tile not in (1, 2):
        char.x = old_x
        char.y = old_y
        return


    # CHECK ENEMY COLLISION
    enemy_index = char.collidelist(enemies)
    if enemy_index != -1:
        char.x = old_x
        char.y = old_y

        enemy = enemies[enemy_index]

        enemy.health -= char.attack
        char.health -= enemy.attack

        if enemy.health <= 0:
            if enemy.bonus == 1:
                heart = Actor("heart")
                heart.pos = enemy.pos
                hearts.append(heart)

            elif enemy.bonus == 2:
                sword = Actor("sword")
                sword.pos = enemy.pos
                swords.append(sword)

            enemies.pop(enemy_index)


# CHECK WIN CONDITION
def check_win():
    global mode, win_status, door_opened, escaping
    
    if char.health <= 0:
        win_status = -1
        mode = "end"
        music.play_once("death")
        return

    # CHOOSE THE CORRECT MAP
    if mode == "game":
        active_map = my_map
    elif mode == "game2":
        active_map = my_map2
    else:
        active_map = my_map3

    player_col = round(char.x / cell.width - 0.5)
    player_row = round(char.y / cell.height - 0.5)

    # OPEN EXIT AFTER COLLECTING ALL CORES
    if not door_opened and len(cores) == 0:
        active_map[6][11] = 2
        door_opened = True


    # CHECK IF PLAYER REACHES EXIT
    if player_col == 11 and player_row == 6:
        if door_opened:
            escaping = True

# Start stage 2
def start_stage2():
    global stage, mode
    global door_opened, escaping, escape_timer, has_sword
    global win_status, occupied_positions

    stage = 2
    mode = "game2"

    # Reset stage 2 exit
    my_map2[6][11] = 1
    door_opened = False

    # Reset escape variables
    escaping = False
    escape_timer = 0

    win_status = 0

    # Reset character
    char.top = cell.height
    char.left = cell.width
    char.health = 100
    char.attack = 5
    has_sword = False
    char.image = "stand"

    # Clear old objects
    cores.clear()
    enemies.clear()
    hearts.clear()
    swords.clear()

    # Reset occupied positions
    occupied_positions = [(1, 1)]

    # Generate stage 2 cores
    for i in range(3):
        position = get_random_position(my_map2)
        core = Actor("core")
        core.topleft = position
        cores.append(core)


    # Generate stage 2 enemies
    for i in range(8):
        position = get_random_position(my_map2)
        enemy = Actor("enemy")
        enemy.topleft = position
        enemy.health = random.randint(15, 25)
        enemy.attack = random.randint(5, 10)
        enemy.bonus = random.randint(0, 2)
        enemies.append(enemy)
        
# Start stage 3
def start_stage3():
    global stage, mode
    global door_opened, escaping, escape_timer, has_sword
    global win_status, occupied_positions

    stage = 3
    mode = "game3"

    # Reset stage 3 exit
    my_map3[6][11] = 1
    door_opened = False

    # Reset escape variables
    escaping = False
    escape_timer = 0

    win_status = 0

    # Reset character
    char.top = cell.height
    char.left = cell.width
    char.health = 100
    char.attack = 5
    has_sword = False
    char.image = "stand"

    # Clear old objects
    cores.clear()
    enemies.clear()
    hearts.clear()
    swords.clear()

    # Reset occupied positions
    occupied_positions = [(1, 1)]

    # Generate stage 3 cores
    for i in range(3):
        position = get_random_position(my_map3)
        core = Actor("core")
        core.topleft = position
        cores.append(core)

    # Generate stage 3 enemies
    for i in range(9):
        position = get_random_position(my_map3)
        enemy = Actor("enemy")
        enemy.topleft = position
        enemy.health = random.randint(20, 30)
        enemy.attack = random.randint(7, 12)
        enemy.bonus = random.randint(0, 2)
        enemies.append(enemy)

def reset_game():
    global stage, mode, win_status
    global door_opened, escaping, escape_timer, has_sword
    global occupied_positions

    # Reset game progress
    stage = 1
    mode = "menu"
    win_status = 0

    # Reset exit
    my_map[6][11] = 1
    my_map2[6][11] = 1
    my_map3[6][11] = 1
    door_opened = False
    escaping = False
    escape_timer = 0

    # Reset character
    char.top = cell.height
    char.left = cell.width
    char.health = 100
    char.attack = 5
    has_sword = False
    char.image = "stand"

    # Clear objects
    cores.clear()
    enemies.clear()
    hearts.clear()
    swords.clear()

    # Reset occupied positions
    occupied_positions = [(1, 1)]

    # Generate Stage 1 cores
    for i in range(3):
        position = get_random_position(my_map)
        core = Actor("core")
        core.topleft = position
        cores.append(core)

    # Generate Stage 1 enemies
    for i in range(7):
        position = get_random_position(my_map)
        enemy = Actor("enemy")
        enemy.topleft = position
        enemy.health = random.randint(10, 20)
        enemy.attack = random.randint(5, 10)
        enemy.bonus = random.randint(0, 2)
        enemies.append(enemy)

# Update game
def update(dt):
    global mode, win_status, escape_timer, has_sword
    check_music()
    if mode != "game" and mode != "game2" and mode != "game3":
        return
    
    # Escaping time
    if escaping:
        escape_timer += dt
        if escape_timer >= 2:
            char.x += cell.width
            win_status = 1
            mode = "end"

        return

    # Collecting hearts
    for i in range(len(hearts)):
        if char.colliderect(hearts[i]):
            char.health += 5
            hearts.pop(i)
            break

    # Collecting cores
    for i in range(len(cores)):
        if char.colliderect(cores[i]):
            cores.pop(i)
            break

    # Collecting swords
    for i in range(len(swords)):
        if char.colliderect(swords[i]):
            char.attack += 5
            has_sword = True
            char.image = 'wsword'
            swords.pop(i)
            break

    check_win()

# Mouse control
def on_mouse_down(pos):
    global mode, stage

    if mode == "menu" and start.collidepoint(pos):
        sounds.click.play()
        mode = "game"

    elif mode == "menu" and control.collidepoint(pos):
        sounds.click.play()
        mode = "control"
    
    elif mode == "control" and back.collidepoint(pos):
        sounds.click.play()
        mode = "menu"

    elif mode == "end" and back.collidepoint(pos):
        sounds.click.play()
        reset_game()

    elif mode == "end" and win_status == 1 and stage < 3 :

        if conti.collidepoint(pos):
            sounds.click.play()
            if stage == 1:
                start_stage2()
            elif stage == 2:
                start_stage3()


pgzrun.go()