import curses
from random import randint

# Inisialisasi layar
stdscr = curses.initscr()
curses.curs_set(0)  # Sembunyikan kursor
sh, sw = stdscr.getmaxyx()  # Dapatkan ukuran layar
w = curses.newwin(sh, sw, 0, 0)  # Buat jendela baru
w.keypad(1)  # Aktifkan keypad
w.timeout(100)  # Timeout untuk input

# Inisialisasi variabel permainan
snk_x = sw // 4  # Posisi awal ular
snk_y = sh // 2
snake = [
    [snk_y, snk_x],
    [snk_y, snk_x - 1],
    [snk_y, snk_x - 2]
]
food = [sh // 2, sw // 2]  # Posisi makanan
w.addch(int(food[0]), int(food[1]), curses.ACS_PI)  # Gambar makanan

key = curses.KEY_RIGHT  # Arah awal ular

while True:
    next_key = w.getch()  # Ambil input dari pengguna
    key = key if next_key == -1 else next_key  # Jika tidak ada input, gunakan input sebelumnya

    # Hitung posisi kepala ular
    new_head = [snake[0][0], snake[0][1]]

    if key == curses.KEY_DOWN:
        new_head[0] += 1
    if key == curses.KEY_UP:
        new_head[0] -= 1
    if key == curses.KEY_LEFT:
        new_head[1] -= 1
    if key == curses.KEY_RIGHT:
        new_head[1] += 1

    # Cek apakah ular menabrak dinding atau dirinya sendiri
    if (new_head[0] in [0, sh] or
            new_head[1] in [0, sw] or
            new_head in snake):
        curses.endwin()  # Akhiri permainan
        quit()

    # Tambahkan kepala baru ke ular
    snake.insert(0, new_head)

    # Cek apakah ular memakan makanan
    if snake[0] == food:
        food = None
        while food is None:
            nf = [
                randint(1, sh - 1),
                randint(1, sw - 1)
            ]
            food = nf if nf not in snake else None
        w.addch(int(food[0]), int(food[1]), curses.ACS_PI)  # Gambar makanan
    else:
        # Hapus ekor ular
        tail = snake.pop()
        w.addch(int(tail[0]), int(tail[1]), ' ')

    # Gambar ular
    w.addch(int(snake[0][0]), int(snake[0][1]), curses.ACS_CKBOARD)

# Akhiri program
curses.endwin()
