# -*- coding: utf-8 -*-
"""
Created on Tue May 25 10:34:28 2021

@author: Alessandro Maimone
"""
import random

def random_walk(n):
    """ return coordinates after 'n' blocK random walk """
    x = 0
    y = 0
    for i in range(n):
        step = random.choice(['N','S','W','E'])
        if step == 'N':
            y = y + 1
        elif step == 'S':
            y = y - 1
        elif step == 'E':
            x = x +1
        else:
            x = x - 1
    return(x,y)

for i in range(25):
    walk = random_walk(10)
    print(walk, "Distance from Home = ", abs(walk[0] + walk[1]))
            
def random_walk2(n):
    """ return coordinates after 'n' blocK random walk """
    x, y = 0, 0
    for i in range(n):
        dx, dy = random.choice([(0, 1), (0, -1), (1, 0), (-1, 0)])
        x += dx
        y += dy
    return (x, y)

for i in range(25):
    walk = random_walk2(10)
    print(walk, "Distance from Home = ", abs(walk[0] + walk[1]))

### Montecarlo Simulation ###

number_of_walks = 20000

for walk_length in range(1, 31):
    no_transport = 0 # Number of walk or fewer blocks from home
    for i in range(number_of_walks):
        (x, y) = random_walk2(walk_length)
        distance = abs(x)+ abs(y)
        if distance <=4:
            no_transport += 1
    no_transport_percentage = float(no_transport)/number_of_walks
    print("Walk size = ", walk_length, " / % of no transport = ", 100*no_transport_percentage)
