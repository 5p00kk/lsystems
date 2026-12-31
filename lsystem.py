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

def render(d, alpha, lsystem):
    image = np.zeros((1000, 1200, 3))
    stack = []
    alpha = np.deg2rad(alpha)

    # pose
    x = image.shape[1]/2
    y = 0
    angle = np.pi/2

    for c in lsystem:
        if c == 'F':
            start = (int(x),int(y))
            x += d * np.cos(angle)
            y += d * np.sin(angle)
            end = (int(x),int(y))
            cv2.line(image, start, end, (255, 0, 0), 1)
        if c == '[':
            stack.append((x,y,angle))
        if c == ']':
            x, y, angle = stack.pop()
        if c == '+':
            angle += alpha
        if c == '-':
            angle -= alpha
    cv2.imshow("output", cv2.flip(image,0))
    cv2.waitKey(-1)

g = Generator()
g.set_axiom("X")
g.add_rule("X", "F[+X][-X]FX")
g.add_rule("F", "FF")
ls = g.run(3)


print(ls)


#render(7, 28.7, ls)