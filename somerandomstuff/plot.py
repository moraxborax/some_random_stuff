


import matplotlib.pyplot as plt

class Plot:
    
    def __init__(self, x, y) -> None:
        self.x = x
        self.y = y
    def plot(self):
        plt.plot(self.x, self.y)
        plt.show()

    
