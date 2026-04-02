from vpython import *
from cube import Cube

scene.background = color.gray(0.5)

size = 0.9
offset = 0.46
thickness = 0.02

cube = Cube()

# =========================
# 色マップ
# =========================
color_map = {
    "U": color.white,
    "D": color.yellow,
    "F": color.green,
    "B": color.blue,
    "R": color.red,
    "L": color.orange
}

# =========================
# コーナー定義
# =========================

corner_pos = [
    vector(1,1,1),      # 0 UFR
    vector(-1,1,1),     # 1 UFL
    vector(-1,1,-1),    # 2 UBL
    vector(1,1,-1),     # 3 UBR
    vector(1,-1,1),     # 4 DFR
    vector(-1,-1,1),    # 5 DFL
    vector(-1,-1,-1),   # 6 DBL
    vector(1,-1,-1),    # 7 DBR
]

corner_colors = [
    ["U","F","R"],
    ["U","L","F"],
    ["U","B","L"],
    ["U","R","B"],
    ["D","R","F"],
    ["D","F","L"],
    ["D","L","B"],
    ["D","B","R"],
]

corner_faces = [
    ["U","F","R"],
    ["U","L","F"],
    ["U","B","L"],
    ["U","R","B"],
    ["D","R","F"],
    ["D","F","L"],
    ["D","L","B"],
    ["D","B","R"],
]

# =========================
# Cubie生成（ローカル面保持）
# =========================

def create_cubie(pos):
    body = box(pos=pos, size=vector(size,size,size), color=color.black)

    stickers = []
    local_faces = []

    if pos.y == 1:
        stickers.append(box(pos=pos+vector(0,offset,0), size=vector(size,thickness,size)))
        local_faces.append("U")
    if pos.y == -1:
        stickers.append(box(pos=pos+vector(0,-offset,0), size=vector(size,thickness,size)))
        local_faces.append("D")
    if pos.z == 1:
        stickers.append(box(pos=pos+vector(0,0,offset), size=vector(size,size,thickness)))
        local_faces.append("F")
    if pos.z == -1:
        stickers.append(box(pos=pos+vector(0,0,-offset), size=vector(size,size,thickness)))
        local_faces.append("B")
    if pos.x == 1:
        stickers.append(box(pos=pos+vector(offset,0,0), size=vector(thickness,size,size)))
        local_faces.append("R")
    if pos.x == -1:
        stickers.append(box(pos=pos+vector(-offset,0,0), size=vector(thickness,size,size)))
        local_faces.append("L")

    return {
        "body": body,
        "stickers": stickers,
        "local_faces": local_faces
    }

corner_cubies = [create_cubie(pos) for pos in corner_pos]

# =========================
# 面ベースねじれ（本質修正）
# =========================

def get_rotated_mapping(cubie_index, orientation):

    base_faces = corner_faces[cubie_index]
    base_colors = corner_colors[cubie_index]

    mapping = {face: color for face, color in zip(base_faces, base_colors)}

    if orientation == 0:
        return mapping

    if orientation == 1:
        return {
            base_faces[0]: mapping[base_faces[2]],
            base_faces[1]: mapping[base_faces[0]],
            base_faces[2]: mapping[base_faces[1]],
        }

    if orientation == 2:
        return {
            base_faces[0]: mapping[base_faces[1]],
            base_faces[1]: mapping[base_faces[2]],
            base_faces[2]: mapping[base_faces[0]],
        }

    print("!!! INVALID ORIENTATION:", orientation)
    return mapping

# =========================
# render（完全デバッグ）
# =========================

def render(cube, tag=""):

    print("\n================ RENDER", tag, "================")

    Cp = cube.state["Cp"]
    Co = cube.state["Co"]

    for i in range(8):

        cubie_index = Cp[i]
        orientation = Co[i]

        cubie = corner_cubies[cubie_index]

        print(f"\n--- POSITION {i} ---")
        print("cubie_index:", cubie_index)
        print("orientation:", orientation)

        # --- 位置更新 ---
        old_pos = cubie["body"].pos
        new_pos = corner_pos[i]
        delta = new_pos - old_pos

        cubie["body"].pos = new_pos
        for s in cubie["stickers"]:
            s.pos += delta

        # --- 色決定 ---
        mapping = get_rotated_mapping(cubie_index, orientation)

        print("mapping(face->color):", mapping)
        print("local_faces:", cubie["local_faces"])
        print("space_faces:", corner_faces[i])

        for idx, s in enumerate(cubie["stickers"]):

            local_face = cubie["local_faces"][idx]

            print("  sticker#", idx)
            print("    local_face:", local_face)

            if local_face in mapping:
                assigned_color = mapping[local_face]
                print("    -> assign:", assigned_color)
                s.color = color_map[assigned_color]
            else:
                print("    -> ERROR: face not found in mapping")

# =========================
# 初期状態
# =========================

render(cube, "INITIAL")

# =========================
# R回転テスト
# =========================

cube.state["Cp"] = [3,1,2,7,0,5,6,4]
cube.state["Co"] = [2,0,0,1,1,0,0,2]

render(cube, "AFTER R")