import json

with open("Rotations.json", "r") as f:
    Rotations = json.load(f)

colors = {
    "U": "color.white",
    "D": "color.yellow",
    "F": "color.green",
    "B": "color.blue",
    "R": "color.red",
    "L": "color.orange"
}

class Cube:
    def __init__(self):
        self.state = {
            "Cp" : [0, 1, 2, 3, 4, 5, 6, 7],
            "Co" : [0, 0, 0, 0, 0, 0, 0, 0],
            "Ep" : [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
            "Eo" : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        }

    def Move(self, Rotation):

        print("Move:", Rotation)
        print("Before Move:", self.state["Eo"])

        ep = self.state["Ep"][:]
        eo = self.state["Eo"][:]

        for i in range(12):
            self.state["Ep"][i] = ep[Rotations[Rotation]["Ep"][i]]
            self.state["Eo"][i] = (eo[Rotations[Rotation]["Ep"][i]] + Rotations[Rotation]["Eo"][i]) % 2

        print("After Move:", self.state["Eo"])
