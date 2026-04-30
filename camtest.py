from src import vecpy as vec
import math
from time import sleep
WIDTH = 50
HEIGHT = 20
midX = WIDTH // 2
midY = HEIGHT // 2
camPos = vec.Vec3d(-0, -0, 2)
camDir = vec.Vec3d(1, 0, 0).normalise()
worldUp = vec.Vec3d(0, 0, 1)
angle = 0

def proj3d(X, Y, Z):
    r = (camDir @ worldUp).normalise()
    u = (r @ camDir).normalise()

    pRelative = vec.Vec3d(X, Y, Z) - camPos
    return vec.Vec3d(r * pRelative, u * pRelative, camDir * pRelative)

def pixel3d(x, y, z, val):
    camCoords = proj3d(x, y, z)
    if camCoords.z <= 0:
        return
    mult = 1 / math.tan(math.pi / 8)
    x1 = int((camCoords.x / camCoords.z) * mult * WIDTH / 2)
    y1 = int((camCoords.y / camCoords.z) * mult * HEIGHT / 2)

    pixel(x1, y1, val)

L = [[" " for i in range(WIDTH)] for j in range(HEIGHT)]

def clear():
    for i in range(HEIGHT):
        for j in range(WIDTH):
            L[i][j] = " "


def f(X, Y):
    return 0.8 * math.sin(X)

res = 10
size = 5   # half-width

def computeL():
    for i in range(int(2 * size * res)):
        for j in range(int(2 * size * res)):

            X = (i / res) - size
            Y = (j / res) - size

            pixel3d(X, Y, f(X,Y), 1)



def printScreen():
    for i in range(HEIGHT):
        hStr = ""
        for j in range(WIDTH):
            hStr += L[i][j]
        print(hStr)
        hStr = ""

def pixel(x, y, val):
    x = midX + x
    y = midY - y

    if not (1 <= x <= WIDTH and 1 <= y <= HEIGHT):
        return

    if val == 0:
        L[y-1][x-1] = " "
    else:
        L[y-1][x-1] = "█"

while True:
    clear()
    computeL()
    printScreen()
    camDir = vec.Vec3d(0.2* (math.cos(angle)) + 1, 0.2 * (math.sin(angle))+1, -1).normalise()
    angle += 0.1
    sleep(0.3)
    print(angle)