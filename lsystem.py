import cv2
import numpy as np

class Generator():
    def __init__(self):
        self.axiom = None
        self.rules = {}

    def set_axiom(self, axiom):
        self.axiom = axiom

    def add_rule(self, prior, posterior):
        if prior in self.rules:
            raise ValueError(f"there already is a rule for {prior}")
        self.rules[prior] = posterior

    def run(self, steps):
        if self.axiom == None or self.rules == None:
            raise ValueError(f"missing axiom or rules")
        translatior = str.maketrans(self.rules)
        retval = self.axiom
        for i in range(steps):
            retval = retval.translate(translatior)
        return retval

def render(d, alpha, lsystem, padding = 0.05):
    image = np.zeros((800, 800, 3))
    stack = []
    segments = []
    alpha = np.deg2rad(alpha)

    # Initial conditions
    x = image.shape[1]/2
    y = 0
    angle = np.pi/2

    # Parse
    for c in lsystem:
        if c == 'F':
            start = (x,y)
            x += d * np.cos(angle)
            y -= d * np.sin(angle)
            end = (x,y)
            segments.append((start, end))
        if c == '[':
            stack.append((x,y,angle))
        if c == ']':
            x, y, angle = stack.pop()
        if c == '+':
            angle += alpha
        if c == '-':
            angle -= alpha

    # Normalize to fit the image
    xs = [pt[0] for s in segments for pt in s]
    ys = [pt[1] for s in segments for pt in s]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    range_x = max_x - min_x        
    range_y = max_y - min_y
    scale = (1-2*padding)*min(image.shape[1]/range_x, image.shape[0]/range_y)
    offset_x = (min_x + range_x/2) - image.shape[1]/2/scale
    offset_y = (min_y + range_y/2) - image.shape[0]/2/scale

    # Render
    for s in segments:
        start = (round((s[0][0]-offset_x)*scale), round((s[0][1]-offset_y)*scale))
        end = (round((s[1][0]-offset_x)*scale), round((s[1][1]-offset_y)*scale))
        cv2.line(image, start, end, (255, 0, 0), 1)

    # show
    cv2.imshow("output", image)
    cv2.waitKey(-1)

g = Generator()
g.set_axiom("X")
g.add_rule("X", "F-[[X]+X]+F[+FX]-X")
g.add_rule("F", "FF")

ls = g.run(6)

render(15, 8, ls)