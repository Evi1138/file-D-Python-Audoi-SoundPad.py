import sys
import pygame
import sounddevice as sd

fs = 44100
chunk = 1024
width, height = 800, 400
line_color = (0, 255, 0)
bg_color = (0,0,0)
line_width = 3

pygame.init()
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Live Audio(Mic)')
clock = pygame.time.Clock()

data = [0.0] * chunk

def audio_callback(indata, frames, time_info, status):
    global data
    if status:
        print("Audio status:", status)

    try:
        channel = indata[:, 0]
        scale = height // 2
        data = [float(sample) * scale for sample in channel]
    except Exception as e:
        print("Помилка обробки аудіо:", e)

stream = sd.InputStream(
    callback=audio_callback,
    channels=1,
    samplerate=fs,
    blocksize=chunk,
    dtype="float32"
)

try:
    stream.start()
except Exception as e:
    print("Не вдалося запустити аудіо-потік:", e)
    pygame.quit()
    sys.exit(1)

running = True
try:
    while running:
        for evt in pygame.event.get():
            if evt.type == pygame.QUIT:
                running = False
            elif evt.type == pygame.KEYDOWN:
                if evt.key == pygame.K_ESCAPE:
                    running = False

        screen.fill(bg_color)

        points = []
        length = len(data)
        for i in range(length):
            sample = data[i]
            x = int(i * width / length)
            y = int(height / 2 + sample)
            points.append((x, y))

        if len(points) > 1:
            pygame.draw.lines(screen, line_color, False, points, line_width)

        pygame.display.flip()
        clock.tick(60)

except KeyboardInterrupt:
    pass
finally:
    try:
        stream.stop()
        stream.close()
    except Exception as e:
        print("Помилка при зупинці stream:", e)
    pygame.quit()











