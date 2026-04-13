from pywaffle import Waffle
import matplotlib.pyplot as plt

data = {
    'A': 40,
    'B': 30,
    'C': 20,
    'D': 10
}

plt.figure(
    FigureClass=Waffle,
    rows=10,
    values=data,
    legend={'loc': 'upper left', 'bbox_to_anchor': (1, 1)}
)

plt.show()