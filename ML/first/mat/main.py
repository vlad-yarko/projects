import matplotlib.pyplot as plt
import numpy as np

RISK = 1000
INTERVAL = 0.01

player1 = 0
player2 = 0

player1_points = [0]
player2_points = [0]

c1 = 'red'
c2 = 'red'

fig, ax = plt.subplots(ncols=1, nrows=2, figsize=(8, 8))

ax[0].set_xlabel('Player 1')
ax[1].set_xlabel('Player 2')

ax[0].set_xticklabels([])
ax[1].set_xticklabels([])

annotations = []
lines = []

ticks = list(range(0, 20, 2))

for i in range(10000):
    x = np.random.randint(-RISK, RISK)
    y = np.random.randint(-RISK, RISK)
    prevplayer1 = player1
    prevplayer2 = player2
    player1 += x
    player2 += y
    if player1 < 0:
        player1 = 0
    if player2 < 0:
        player2 = 0
    if player1 > prevplayer1:
        c1 = 'green'
    else:
        c1 = 'red'
    if player2 > prevplayer2:
        c2 = 'green'
    else:
        c2 = 'red'
    player1_points.append(player1)
    player2_points.append(player2)
    ax[0].plot(player1_points, color=c1)
    ax[1].plot(player2_points, color=c2)

    for annotation in annotations:
        annotation.remove()
    for line in lines:
        line.remove()

    annotation1 = ax[0].annotate(f'{player1}', xy=(len(player1_points) - 1, player1), xytext=(len(player1_points)-1, player1 + 5),
                   arrowprops=dict(facecolor='black', arrowstyle='->'), fontsize=8)
    annotation2 = ax[1].annotate(f'{player2}', xy=(len(player2_points) - 1, player2), xytext=(len(player2_points)-1, player2 + 5),
                   arrowprops=dict(facecolor='black', arrowstyle='->'), fontsize=8)

    line1 = ax[0].axhline(y=player1)
    line2 = ax[1].axhline(y=player2)

    annotations = [annotation1, annotation2]
    lines = [line1, line2]

    plt.pause(INTERVAL)

plt.show()
