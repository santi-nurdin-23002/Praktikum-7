import pygame
import sys

# 1. Inisialisasi semua modul Pygame
pygame.init()

# 2. Pengaturan ukuran layar
lebar_layar = 800
tinggi_layar = 600
layar = pygame.display.set_mode((lebar_layar, tinggi_layar))
pygame.display.set_caption("Praktikum 6: Memuat Gambar")

# 3. Memuat gambar dari file
try:
    gambar_pemain = pygame.image.load('kelinci.webp').convert_alpha()
    gambar_pemain = pygame.transform.scale(gambar_pemain, (100,100))
except pygame.error as e:
    print("Error: Tidak dapat memuat gambar 'kelinci.webp'")
    print(e)
    sys.exit()

# 4. Posisi awal kelinci
XG = 0   # posisi horizontal awal

# 5. Game Loop
while True:
    # 6. Manajemen Event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 7. Logika Gerak Horizontal
    XG += 3      # gerak ke kanan
    if XG > lebar_layar:
        XG = -100   # reset dari kiri (kelinci keluar dulu)

    # 8. Gambar ke layar
    layar.fill((200, 200, 200))
    layar.blit(gambar_pemain, (XG, 50))

    pygame.display.flip()
