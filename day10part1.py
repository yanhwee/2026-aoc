

from enum import StrEnum


class Cell(StrEnum):
    OPEN = '.'
    OBSTACLE = '#'
    ROBOT = '@'
    SHELTER = 'S'

'''
lazy;
i think it can be solved with dijkstra.
i did think about bfs but the issue is the size of the frontier.
'''