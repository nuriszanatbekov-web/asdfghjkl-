import pygame
import time 

pygame.init()
pygame.mixer.init()
clock = pygame.time.Clock()
display = pygame.display.set_mode((700, 500))
pygame.display.set_caption("Game Python5")
icons = pygame.image.load("icons/тансан.jpg")
pygame.display.set_icon(icons)

walk_right = [
     pygame.image.load("herosprite/persn1-removebg-preview.png"),
     pygame.image.load("herosprite/persn2-removebg-preview.png"),
     pygame.image.load("herosprite/persn3-removebg-preview.png"),
     pygame.image.load("herosprite/perns4-removebg-preview.png"),
     pygame.image.load("herosprite/persn5-removebg-preview.png"),
     pygame.image.load("herosprite/persn6-removebg-preview.png"),
]

walk_left = [ 
     pygame.image.load("image/herosprite2/persns1.png"),
     pygame.image.load("image/herosprite2/persns2.png"),
     pygame.image.load("image/herosprite2/persns3.png"),
     pygame.image.load("image/herosprite2/persns4.png"),
     pygame.image.load("image/herosprite2/persns5.png"),
     pygame.image.load("image/herosprite2/persns6.png"),
]

walk_leftt = [
     pygame.image.load("image/monsters/monster1.png"),
     pygame.image.load("image/monsters/monster2.png"),
     pygame.image.load("image/monsters/monster3.png"),
     pygame.image.load("image/monsters/monster4.png"),
     pygame.image.load("image/monsters/monster5.png"),
     pygame.image.load("image/monsters/monster6.png"),
]    

# --- Фондор ---
fon = pygame.image.load("icons/portall2.jpg")
bg = pygame.image.load("image/foon2.jpg")
current_bg = bg


# blok2 = pygame.image.load("блок/блок2.png")
# blok2_x = 200
# blok2_y = 180
# blok3 = pygame.image.load("блок/блок3.png")
# blok3_x = 450
# blok3_y = 250

portal = pygame.image.load("icons/portall.png")
portal_x = -1000

bonus = pygame.image.load("icons/bonus.png")
bonus_x = 500
bonus_y = 340
bonus_active = True
bonus_taken_time = 0
speed_bonus = False

zombi_x = 500
zombi_y = 300
zombi_count = 0
zombi_alive = True
zombi_respawn_time = 0

bg_x = 0
ss = pygame.image.load("image/roceta/сам.png")
ss_x = 800
ss_y = 20
roceta = pygame.image.load("image/roceta/бомба.png")
roceta_x = 800
roceta_y = 20
вызрв = pygame.image.load("image/roceta/вызрв.png")
вызрв_x = 120
вызрв_y = 340

pygame.mixer.music.load("image/music/музыка.mp3")
pygame.mixer.music.play(-1)

player_x = 120
player_y = 340
player_count = 0
derrection = "right"

rasengan_img = pygame.image.load("расенган/расенганн.png")
rasengans = []
rasengan = pygame.image.load("расенган/чидори.png")

chidori_img = pygame.image.load("расенган/чидори.png")
chidori_list = []

is_jump = False
jump_count = 10
can_shoot = True
can_chidori = True

run = True
player_alive = True

explosion_active = False
explosion_timer = 0
EXPLOSION_TIME = 30

# --- Порталга өттү беле деген текшерүү ---
in_portal_world = False

# --- Базалык ылдамдык ---
player_speed = 20

while run:
    display.blit(current_bg, (bg_x, 0))
    display.blit(current_bg, (bg_x + 600, 0))
    display.blit(ss, (ss_x, ss_y))
    display.blit(ss, (ss_x + 500, ss_y))
    display.blit(roceta, (roceta_x, roceta_y))
    display.blit(portal, (portal_x, 270))
    # display.blit(blok2, (blok2_x, blok2_y))
    # display.blit(blok3, (blok3_x, blok3_y))




    # --- Бонус көрсөтүү ---
    if bonus_active:
        display.blit(bonus, (bonus_x, bonus_y))

    ss_kvad = ss.get_rect(topleft=(ss_x, ss_y))
    player_kvad = walk_right[0].get_rect(topleft=(player_x, player_y))
    portal_kvad = portal.get_rect(topleft=(portal_x, 270))
    bonus_kvad = bonus.get_rect(topleft=(bonus_x, bonus_y))

    # --- Бонус алуу ---
    if bonus_active and player_kvad.colliderect(bonus_kvad):
        bonus_active = False
        speed_bonus = True
        bonus_taken_time = time.time()
        player_speed *= 2  # эки эсе ылдамдык
        print("Бонус алынды! Скорость жогорулады!")

    # --- Бонус убактысы өттүбү ---
    if speed_bonus and time.time() - bonus_taken_time >= 4:
        speed_bonus = False
        player_speed //= 2  # кайра нормалдуу
        print("Скорость кайра нормалдуу болду.")

    # --- Порталга кирүү ---
    if player_kvad.colliderect(portal_kvad) and not in_portal_world:
        current_bg = fon
        in_portal_world = True
        portal_x = -2000
        print("Порталга кирди — фон өзгөрдү!")

    if player_kvad.colliderect(ss_kvad):
        print("game over")
        
    # --- Жарылуу ---
    if explosion_active:
        display.blit(вызрв, (вызрв_x, вызрв_y))
        explosion_timer -= 1
        if explosion_timer <= 0:
            explosion_active = False

    # --- Каарман ---
    if player_alive:
        if derrection == "right":
            display.blit(walk_right[player_count], (player_x, player_y))
        else:
            display.blit(walk_left[player_count], (player_x, player_y))
    else:
        font = pygame.font.SysFont("Arial", 60, True)
        txt = font.render("game over", True, (255, 0, 0))
        display.blit(txt, (200, 200))
        pygame.display.update()
        time.sleep(2)
        break

    # --- Зомби ---
    if zombi_alive:
        zombi_count = (zombi_count + 1) % len(walk_leftt)
        display.blit(walk_leftt[zombi_count], (zombi_x, zombi_y))
        zombi_x -= 5
        if zombi_x < -100:
            zombi_x = 800
    else:
        if time.time() - zombi_respawn_time >= 3:
            zombi_alive = True
            zombi_x = 800

    # --- Расенган ---
    for r in rasengans[:]:
        if derrection == "right":
            r[0] += 15
        else:
            r[0] -= 15
        display.blit(rasengan_img, (r[0], r[1]))

        if r[0] > 700 or r[0] < -50:
            rasengans.remove(r)
            continue

        if zombi_alive:
            zombi_rect = walk_leftt[0].get_rect(topleft=(zombi_x, zombi_y))
            ras_rect = rasengan_img.get_rect(topleft=(r[0], r[1]))
            if ras_rect.colliderect(zombi_rect):
                zombi_alive = False
                zombi_respawn_time = time.time()
                rasengans.remove(r)
    
    # --- Чидори ---
    for c in chidori_list[:]:
        if derrection == "right":
            c[0] += 20
        else:
            c[0] -= 20
        display.blit(chidori_img, (c[0], c[1]))

        if c[0] > 700 or c[0] < -50:
            chidori_list.remove(c)

        if zombi_alive:
            zombi_rect = walk_leftt[0].get_rect(topleft=(zombi_x, zombi_y))
            chid_rect = chidori_img.get_rect(topleft=(c[0], c[1]))
            if chid_rect.colliderect(zombi_rect):
                zombi_alive = False
                zombi_respawn_time = time.time()
                chidori_list.remove(c)

    # --- Коллизия ---
    if zombi_alive:
        player_rect = walk_right[0].get_rect(topleft=(player_x, player_y))
        zombi_rect = walk_leftt[0].get_rect(topleft=(zombi_x, zombi_y))
        if player_rect.colliderect(zombi_rect):
            player_alive = False

    if explosion_active and player_alive:
        player_rect = walk_right[0].get_rect(topleft=(player_x, player_y))
        boom_rect = вызрв.get_rect(topleft=(вызрв_x, вызрв_y))
        if player_rect.colliderect(boom_rect):
            player_alive = False

    # --- Баскычтар ---
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
        derrection = "left"
    elif keys[pygame.K_RIGHT] and player_x < 550:
        player_x += player_speed
        derrection = "right"

    if keys[pygame.K_n]:
        if can_shoot:
            rasengans.append([player_x + 50, player_y + 40])
            can_shoot = False
    else:
        can_shoot = True

    if keys[pygame.K_v]:
        if can_chidori:
            chidori_list.append([player_x + 50, player_y + 40])
            can_chidori = False
    else:
        can_chidori = True

    # --- Секирүү ---
    if not is_jump:
        if keys[pygame.K_SPACE]:
            is_jump = True
    else:
        if jump_count >= -10:
            neg = 1
            if jump_count < 0:
                neg = -1
            player_y -= (jump_count ** 2) * 0.6 * neg
            jump_count -= 1
        else:
            is_jump = False
            jump_count = 10

    # --- Анимация ---
    player_count = (player_count + 1) % len(walk_right)

    # --- Фон кыймылы ---
    bg_x -= 2
    if bg_x <= -600:
        bg_x = 0
 
    bonus_x -= 8
    if bonus_x <=-700:
        bonus_x = 4
         

    # --- Портал кыймылы ---
    if not in_portal_world:
        portal_x -= 5
        if portal_x <= -2000:
            portal_x = 800

    ss_x -= 8
    if ss_x <= -600:
        ss_x = 0
    roceta_x -= 8
    roceta_y += 4

    if roceta_y >= 340 and not explosion_active:
        explosion_active = True
        explosion_timer = EXPLOSION_TIME
        roceta_x = -1000
        roceta_y = -1000

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    clock.tick(20)

pygame.quit()
