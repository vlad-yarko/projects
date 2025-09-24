from my_module import x_and_y
from matplotlib import pyplot

x, y = x_and_y()

pyplot.plot(x)
pyplot.xlabel('X')
pyplot.ylabel("Y")
pyplot.grid(True)

pyplot.show()