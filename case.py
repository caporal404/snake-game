from params import SNAKE_COLOR # type: ignore

class Case:
    def __init__(self, canvas, color=SNAKE_COLOR, coords=[]):
        self.color = color
        self.coords = coords
        self.canvas = canvas
    
    def draw(self):
        self.canvasElement = self.canvas.create_rectangle(self.coords[0], self.coords[1], self.coords[2], self.coords[3], fill=self.color)

    def delete(self):
        self.canvas.delete(self.canvasElement)

    def copy(self, case): # type: ignore
        case.color = self.color
        case.coords = self.coords
        case.canvas = self.canvas
        case.canvasElement = self.canvasElement
