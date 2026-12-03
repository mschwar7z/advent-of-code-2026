# Day 2, part 1 (first star): solved. distance_of_program() sums the robot's
# travel distance over the input, with the color wheel "roygbv" and a
# starting position of 'r'.
#Robot is traveling, here's some code
pos = {c: i for i, c in enumerate("roygbv")}

def distance(a, b):
    d = (pos[b] - pos[a]) % 6
    return d if d != 0 else 6

def distance_of_program(data):
    chars = [char for char in data]
    i, dist = 0, 0

    for i in range(len(chars)):
        if dist == 0:
            dist += distance('r', chars[i])
        else:
            dist += distance(chars[i-1], chars[i])
    print(dist)


with open("Input Data/inputDataDay2.txt") as f:
    data = f.read().strip()

distance_of_program(data)