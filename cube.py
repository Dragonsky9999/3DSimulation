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
        cp = self.state["Cp"][:]
        ep = self.state["Ep"][:]

        self.state["Cp"] = [cp[i] for i in Rotations[Rotation]["Cp"]]
        self.state["Ep"] = [ep[i] for i in Rotations[Rotation]["Ep"]]
       