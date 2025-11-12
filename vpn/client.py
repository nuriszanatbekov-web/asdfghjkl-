# # server_bind = (('0.0.0.0', 5555))

# import pygame
# import socket
# import threading
# import pickle

# # --- Настройки Pygame ---
# pygame.init()
# WIDTH, HEIGHT = 500, 500
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Client: Красный квадрат")
# clock = pygame.time.Clock()

# # --- Игроки ---
# player_pos = [225, 225]     # свой
# other_pos = [100, 100]        # чужой

# # --- Настройки подключения ---
# SERVER_IP = '26.105.133.117'  # ← сюда вставь IP сервера, например: '26.45.123.1'
# SERVER_PORT = 5555

# client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# client.connect((SERVER_IP, SERVER_PORT))
# print("Подключились к серверу")

# # --- Получение данных от сервера ---
# def recv_data():
#     global other_pos
#     while True:
#         try:
#             data = client.recv(1024)
#             if data:
#                 other_pos = pickle.loads(data)
#         except:
#             break

# threading.Thread(target=recv_data, daemon=True).start()

# # --- Игровой цикл ---
# running = True
# while running:
#     clock.tick(60)
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False

#     # Управление WASD
#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_a]:
#         player_pos[0] -= 5
#     if keys[pygame.K_d]:
#         player_pos[0] += 5
#     if keys[pygame.K_w]:
#         player_pos[1] -= 5
#     if keys[pygame.K_s]:
#         player_pos[1] += 5
#     print("КЛИЕНТ | Я:", player_pos, "| СЕРВЕР:", other_pos)
          
#     # Отправка своей позиции серверу
#     try:
#         client.sendall(pickle.dumps(player_pos))
#     except:
#         pass

#     # Отладка
#     print("Рисуем:", player_pos, other_pos)

#     # Отрисовка
#     screen.fill((30, 30, 30))
#     pygame.draw.rect(screen, (255, 0, 0), (*player_pos, 50, 50))    # красный — клиент
#     pygame.draw.rect(screen, (0, 255, 0), (*other_pos, 50, 50))     # зелёный — сервер
#     pygame.display.flip()

# pygame.quit()
# client.close()

import pygame
import socket
import threading
import pickle

# --- Pygame init ---
pygame.init()
WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Client: Красный квадрат")
clock = pygame.time.Clock()

# --- Игроки ---
player_pos = [300, 300]     # свой
other_pos = [100, 100]      # чужой (сервер)

# --- IP сервера (УКАЗЫВАЙ СВОЙ VPN IP ТУТ) ---
SERVER_IP = '26.105.133.117'  # <-- замените на IP сервера из Radmin VPN
SERVER_PORT = 5555

# --- Сеть ---
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, SERVER_PORT))
print("Клиент подключился к серверу")

def recv_data():
    global other_pos
    while True:
        try:
            data = client.recv(1024)
            if data:
                other_pos = pickle.loads(data)
        except:
            break

threading.Thread(target=recv_data, daemon=True).start()

# --- Game loop ---
running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        player_pos[0] -= 5
    if keys[pygame.K_d]:
        player_pos[0] += 5
    if keys[pygame.K_w]:
        player_pos[1] -= 5
    if keys[pygame.K_s]:
        player_pos[1] += 5

    try:
        client.sendall(pickle.dumps(player_pos))
    except:
        pass

    # 🔴 Отладка
    print("КЛИЕНТ | Я:", player_pos, "| СЕРВЕР:", other_pos)

    screen.fill((0, 0, 0))  # фон чёрный
    pygame.draw.rect(screen, (255, 0, 0), (*player_pos, 50, 50))   # красный — клиент
    pygame.draw.rect(screen, (0, 255, 0), (*other_pos, 50, 50))    # зелёный — сервер
    pygame.display.flip()

pygame.quit()
client.close()