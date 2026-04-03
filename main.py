import math
from random import choice, shuffle

from vpython import *
from cube import Cube

scene.background = color.gray(0.5)

size = 0.9
offset = 0.46
thickness = 0.02

cube = Cube()

color_map = {
    "U": color.white,
    "D": color.yellow,
    "F": color.green,
    "B": color.blue,
    "R": color.red,
    "L": color.orange
}

#エッジ
edgePositions = [
    vector(1,1,0),    # 0 UR
    vector(0,1,1),    # 1 UF
    vector(-1,1,0),   # 2 UL
    vector(0,1,-1),   # 3 UB
    vector(1,-1,0),   # 4 DR
    vector(0,-1,1),   # 5 DF
    vector(-1,-1,0),  # 6 DL
    vector(0,-1,-1),  # 7 DB
    vector(1,0,1),    # 8 FR
    vector(-1,0,1),   # 9 FL
    vector(-1,0,-1),  # 10 BL
    vector(1,0,-1),   # 11 BR
]

edgeColors = [
    ["U","R"],
    ["U","F"],
    ["U","L"],
    ["U","B"],
    ["D","R"],
    ["D","F"],
    ["D","L"],
    ["D","B"],
    ["F","R"],
    ["F","L"],
    ["B","L"],
    ["B","R"],
]

def createEdge(pos):
    body = box(pos=edgePositions[pos], size=vector(size,size,size), color=color.black)

    part = cube.state["Ep"][pos]
    orientation = cube.state["Eo"][pos]

    stickers = edgeColors[part]

    if orientation % 2 == 1:
        stickers = stickers[::-1]

    last4Edges = False

    if pos >= 8:
        last4Edges = True
    
    if edgePositions[pos].y != 0:
        box(
            pos = edgePositions[pos]+(offset * edgePositions[pos].y * vector(0,1,0)),
            size = vector(size,thickness,size),
            color = color_map[stickers[0]]
        )

    if edgePositions[pos].z != 0:
        box(
            pos = edgePositions[pos]+(offset * edgePositions[pos].z * vector(0,0,1)),
            size = vector(size,size,thickness),
            color = color_map[stickers[0]] if last4Edges else color_map[stickers[1]]
        )
        
    if edgePositions[pos].x != 0:
        box(
            pos = edgePositions[pos]+(offset * edgePositions[pos].x * vector(1,0,0)),
            size = vector(thickness,size,size),
            color = color_map[stickers[1]]
        )
    
    return body



#キー入力
def keyInput(evt):
    key = evt.key
    global running
    if key == "q":
        running = False
    if key == "u":
        cube.Move("U")
    if key == "U":
        cube.Move("U'") * 3
    elif key == "d":
        cube.Move("D")
    elif key == "D":
        cube.Move("D'") * 3
    elif key == "f":
        cube.Move("F")
    elif key == "F":
        cube.Move("F'") * 3
    elif key == "b":
        cube.Move("B")
    elif key == "B":
        cube.Move("B'") * 3
    elif key == "r":
        cube.Move("R")
    elif key == "R":
        cube.Move("R'") * 3
    elif key == "l":
        cube.Move("L")
    elif key == "L":
        cube.Move("L'") * 3
    if key == "s":
        shuffle()
    if key == "S":
        cube.state = {
            "Cp" : [0, 1, 2, 3, 4, 5, 6, 7],
            "Co" : [0, 0, 0, 0, 0, 0, 0, 0],
            "Ep" : [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
            "Eo" : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        }
    

def shuffle():
    moves = ["U", "D", "F", "B", "R", "L"]
    scramble = []

    for _ in range(20):
        move = choice(moves)
        cube.Move(move)
        scramble.append(move)

    print("Shuffled",scramble)


scene = canvas(title="3D Cube", width=500, height=300, background=color.gray(0.5))
scene.visible = True
scene.bind('keydown', keyInput)

running = True
theta = 0



while running:
    rate(40)  # 60から10に下げてイベント処理を改善
    for edge in range(12):
        createEdge(edge)
    theta += 0.005
    scene.camera.pos = vector(5 * cos(theta), 3, 5 * sin(theta))
    scene.camera.axis = vector(0,0,0) - scene.camera.pos