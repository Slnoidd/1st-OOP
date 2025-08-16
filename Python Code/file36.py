import time
def animate_line(text, delay=0.08):
    for c in text:
        print(c, end='', flush=True)
        time.sleep(delay)
    print()

lyrics = [
          ("mama", 0),
          ("just killed a man", 2),
          ("put a gun against his head", 4),
          ]

start_time = time.time()
for line, lyric_time in lyrics:
    while time.time() - start_time < lyric_time:
        time.sleep(0.1)
    animate_line(line, delay=0.06)

