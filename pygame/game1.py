# import pygame

# pygame.init()
# pygame.mixer.init()
# clock = pygame.time.Clock()
# display = pygame.display.set_mode((700, 500))
# pygame.display.set_caption("Game Python5")
# icons = pygame.image.load("icons/тансан.jpg")
# pygame.display.set_icon(icons)


# walk_right =[
#      pygame.image.load("herosprite/persn1-removebg-preview.png"),
#      pygame.image.load("herosprite/persn2-removebg-preview.png"),
#      pygame.image.load("herosprite/persn3-removebg-preview.png"),
#      pygame.image.load("herosprite/perns4-removebg-preview.png"),
#      pygame.image.load("herosprite/persn5-removebg-preview.png"),
#      pygame.image.load("herosprite/persn6-removebg-preview.png"),
# ]

# walk_left = [ 
#      pygame.image.load("image/herosprite2/persns1.png"),
#      pygame.image.load("image/herosprite2/persns2.png"),
#      pygame.image.load("image/herosprite2/persns3.png"),
#      pygame.image.load("image/herosprite2/persns4.png"),
#      pygame.image.load("image/herosprite2/persns5.png"),
#      pygame.image.load("image/herosprite2/persns6.png"),
# ]

# zombi_count = 0

# walk_leftt =[
#      pygame.image.load("image/monsters/monster1.png"),
#      pygame.image.load("image/monsters/monster2.png"),
#      pygame.image.load("image/monsters/monster3.png"),
#      pygame.image.load("image/monsters/monster4.png"),
#      pygame.image.load("image/monsters/monster5.png"),
#      pygame.image.load("image/monsters/monster6.png"),

# ]    

# zombi_x = 500        
# zombi_y = 300


# bg = pygame.image.load("image/foon2.jpg")
# bg_x = 0
# ss =pygame.image.load("image/roceta/сама.png")
# ss_x=0
# roceta = pygame.image.load("image/roceta/бомба.png")
# roceta_x = 0
# roceta_y = 0
# pygame.mixer.music.load("image/music/музыка.mp3")
# pygame.mixer.music.play(-1)

# player_x = 120
# player_y = 340
  
# player_count = 0 
# derrection = "right"

# is_jump = False
# jump_count = 10

# run = True
# while run:
#      display.blit(bg, (bg_x, 0))
#      display.blit(bg, (bg_x + 600, 0))
#      display.blit(ss,(ss_x, 0))
#      display.blit(ss,(ss_x +500, 0))
#      # display.blit(roceta,(roceta_x, 0))
#      # display.blit(roceta,(roceta_x +300, 0))
#      if derrection == "right":
#       display.blit(walk_right[player_count], (player_x, player_y))
#      else:
#       display.blit(walk_left[player_count], (player_x, player_y))
#      zombi_count = (zombi_count + 1) % len(walk_leftt)
#      display.blit(walk_leftt[zombi_count], (zombi_x,zombi_y ))

#      player_kvad =walk_right [0].get_rect(topleft =(player_x, player_y))
#      zombi_kvad =walk_leftt[0].get_rect(topleft = (zombi_x, zombi_y))

#      if player_kvad.colliderect(zombi_kvad):
#          print("Game over")
#          break




#      zombi_count -= 10
#      if zombi_count <-100:
#        zombi_count = 800 
#      zombi_x -= 10
#      if zombi_x < -50:
#          zombi_x = 800

 
#      keys = pygame.key.get_pressed()
#      if keys[pygame.K_LEFT] and player_x >0:
#           player_x -= 20
#           derrection = "left"

#      elif keys[pygame.K_RIGHT] and player_x < 600 -150:
#           player_x += 20
#           derrection = "right"
     
#      if not(is_jump):
#           if keys[pygame.K_SPACE]:
#                is_jump =True
#      else:
#           if jump_count >= -10:
#                   neg = 1
#                   if jump_count < 0:
#                       neg = -1
#                   player_y -= (jump_count ** 2) * 0.5 * neg
#                   jump_count -= 1
#           else:
#                is_jump = False
#                jump_count = 10
          

#      if player_count == 1:
#           player_count = 0 
#      else:
#           player_count += 1
     
#      bg_x -=2
#      if bg_x ==-600:
#           bg_x = 0
#      ss_x -=10
#      if ss_x ==-600:
#           ss_x = 0
#      roceta_x -=10
#      roceta_y -= 5

#      pygame.display.update()

#      for event in pygame.event.get():
#           if event.type == pygame.QUIT:
#                run = False

#      clock.tick(40)
# pygame.quit()






#  import pygame
# import time

# pygame.init()
# pygame.mixer.init()
# clock = pygame.time.Clock()
# display = pygame.display.set_mode((700, 500))
# pygame.display.set_caption("Game Python5")
# icons = pygame.image.load("icons/тансан.jpg")
# pygame.display.set_icon(icons)

# walk_right = [
#      pygame.image.load("herosprite/persn1-removebg-preview.png"),
#      pygame.image.load("herosprite/persn2-removebg-preview.png"),
#      pygame.image.load("herosprite/persn3-removebg-preview.png"),
#      pygame.image.load("herosprite/perns4-removebg-preview.png"),
#      pygame.image.load("herosprite/persn5-removebg-preview.png"),
#      pygame.image.load("herosprite/persn6-removebg-preview.png"),
# ]

# walk_left = [ 
#      pygame.image.load("image/herosprite2/persns1.png"),
#      pygame.image.load("image/herosprite2/persns2.png"),
#      pygame.image.load("image/herosprite2/persns3.png"),
#      pygame.image.load("image/herosprite2/persns4.png"),
#      pygame.image.load("image/herosprite2/persns5.png"),
#      pygame.image.load("image/herosprite2/persns6.png"),
# ]

# walk_leftt = [
#      pygame.image.load("image/monsters/monster1.png"),
#      pygame.image.load("image/monsters/monster2.png"),
#      pygame.image.load("image/monsters/monster3.png"),
#      pygame.image.load("image/monsters/monster4.png"),
#      pygame.image.load("image/monsters/monster5.png"),
#      pygame.image.load("image/monsters/monster6.png"),
# ]    

# zombi_x = 500
# zombi_y = 300
# zombi_count = 0
# zombi_alive = True
# zombi_respawn_time = 0  # тирилүү убактысын сактайбыз

# bg = pygame.image.load("image/foon2.jpg")
# bg_x = 0
# ss = pygame.image.load("image/roceta/сам.png")
# ss_x = 800
# ss_y = 20
# roceta = pygame.image.load("image/roceta/бомба.png")
# roceta_x =800
# roceta_y = 20
# вызрв = pygame.image.load("iamge/roceta/вызрв.png")
# вызрв_x = 120
# вызрв_y =340
# pygame.mixer.music.load("image/music/музыка.mp3")
# pygame.mixer.music.play(-1)

# player_x = 120
# player_y = 340
# player_count = 0
# derrection = "right"

# # расенган сүрөтү жана тизмеси
# rasengan_img = pygame.image.load("расенган/расенганн.png")
# rasengans = []
# rasengan = pygame.image.load("расенган/чидори.png")


# is_jump = False
# jump_count = 10

# can_shoot = True  # N басканда бир эле жолу атылыш үчүн

# run = True
# player_alive = True

# while run:
#     display.blit(bg, (bg_x, 0))
#     display.blit(bg, (bg_x + 600, 0))

#     display.blit(ss, (ss_x, ss_y))
#     display.blit(ss, (ss_x + 500, ss_y))
#     display.blit(roceta, (roceta_x, roceta_y))
  
#     # Каарман тирүү болсо гана
#     if player_alive:
#         if derrection == "right":
#             display.blit(walk_right[player_count], (player_x, player_y))
#         else:
#             display.blit(walk_left[player_count], (player_x, player_y))
#     else:
#         font = pygame.font.SysFont("Arial", 60, True)
#         txt = font.render("game over", True, (255, 0, 0))
#         display.blit(txt, (200, 200))
#         pygame.display.update()
#         time.sleep(2)
#         break

#     # Зомби жандуу болсо гана
#     if zombi_alive:
#         zombi_count = (zombi_count + 1) % len(walk_leftt)
#         display.blit(walk_leftt[zombi_count], (zombi_x, zombi_y))
#         zombi_x -= 5
#         if zombi_x < -100:
#             zombi_x = 800
#     else:
#         # Эгер зомби өлсө, 3 секундадан кийин кайра тирилет
#         if time.time() - zombi_respawn_time >= 3:
#             zombi_alive = True
#             zombi_x = 800
#             print("🧟 Зомби тирилди!")

#     # Расенгандарды жаңыртуу
#     for r in rasengans[:]:
#         if derrection == "right":
#             r[0] += 15
#         else:
#             r[0] -= 15
#         display.blit(rasengan_img, (r[0], r[1]))

#         # экрандан чыгып кетсе — өчүрөбүз
#         if r[0] > 700 or r[0] < -50:
#             rasengans.remove(r)
#             continue

#         # зомби менен кагылышуу
#         if zombi_alive:
#             zombi_rect = walk_leftt[0].get_rect(topleft=(zombi_x, zombi_y))
#             ras_rect = rasengan_img.get_rect(topleft=(r[0], r[1]))
#             if ras_rect.colliderect(zombi_rect):
#                 zombi_alive = False
#                 zombi_respawn_time = time.time()
#                 rasengans.remove(r)
#                 print("🎯 Зомби өлдү!")

#     # Зомби адамга тийсе — адам өлөт
#     if zombi_alive:
#         player_rect = walk_right[0].get_rect(topleft=(player_x, player_y))
#         zombi_rect = walk_leftt[0].get_rect(topleft=(zombi_x, zombi_y))
#         if player_rect.colliderect(zombi_rect):
#             player_alive = False
#             print("💀 Адам өлдү!")

#     # Баскычтар
#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_LEFT] and player_x > 0:
#         player_x -= 20
#         derrection = "left"
#     elif keys[pygame.K_RIGHT] and player_x < 550:
#         player_x += 20
#         derrection = "right"

#     # N басканда расенган бир жолу атылат
#     if keys[pygame.K_n]:
#         if can_shoot:
#             rasengans.append([player_x + 50, player_y + 40])
#             can_shoot = False

#     else : 
#         can_shoot = True  # баскыч бошотулганда кайра уруксат берилет

#     # Секирүү логикасы
#     if not is_jump:
#         if keys[pygame.K_SPACE]:
#             is_jump = True
#     else:
#         if jump_count >= -10:
#             neg = 1
#             if jump_count < 0:
#                 neg = -1
#             player_y -= (jump_count ** 2) * 0.6 * neg
#             jump_count -= 1
#         else:
#             is_jump = False
#             jump_count = 10

#     # Анимация жаңыртуу
#     player_count = (player_count + 1) % len(walk_right )

#     # Фон кыймылы
#     bg_x -= 2
#     if bg_x <= -600:
#         bg_x = 0

#     ss_x -= 8
#     if ss_x <= -600:
#         ss_x = 0
#     roceta_x -= 8
#     roceta_y += 4




#     pygame.display.update()

#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             run = False

#     clock.tick(60)

# pygame.quit()