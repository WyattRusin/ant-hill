import os
import random
import time

WIDTH = 40
HEIGHT = 20
HILL = (WIDTH // 2, HEIGHT // 2)


class Ant:
    def __init__(self):
        self.x, self.y = HILL
        self.has_food = False

    def move(self, food):
        if self.has_food:
            self.step_toward(HILL)
        elif food:
            closest = min(food, key=self.distance)
            if self.distance(closest) < 8:
                self.step_toward(closest)
            else:
                self.wander()
        else:
            self.wander()

    def distance(self, spot):
        return abs(spot[0] - self.x) + abs(spot[1] - self.y)

    def step_toward(self, spot):
        if self.x != spot[0] and (self.y == spot[1] or random.random() < 0.5):
            self.x += 1 if spot[0] > self.x else -1
        elif self.y != spot[1]:
            self.y += 1 if spot[1] > self.y else -1

    def wander(self):
        dx, dy = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        self.x = max(0, min(WIDTH - 1, self.x + dx))
        self.y = max(0, min(HEIGHT - 1, self.y + dy))


def drop_food(food):
    spot = (random.randrange(WIDTH), random.randrange(HEIGHT))
    if spot != HILL:
        food.add(spot)


def draw(ants, food, stored, day):
    grid = [["."] * WIDTH for _ in range(HEIGHT)]
    for x, y in food:
        grid[y][x] = "*"
    for ant in ants:
        grid[ant.y][ant.x] = "A" if ant.has_food else "a"
    grid[HILL[1]][HILL[0]] = "H"
    os.system("cls" if os.name == "nt" else "clear")
    for row in grid:
        print(" ".join(row))
    print(f"\nDay {day}   Ants: {len(ants)}   Food stored: {stored}")
    print("Press Ctrl+C to quit")


def tick(ants, food, stored):
    if random.random() < 0.3:
        drop_food(food)
    for ant in ants:
        ant.move(food)
        spot = (ant.x, ant.y)
        if not ant.has_food and spot in food:
            food.remove(spot)
            ant.has_food = True
        elif ant.has_food and spot == HILL:
            ant.has_food = False
            stored += 1
    if stored >= 5:
        stored -= 5
        ants.append(Ant())
    return stored


def main():
    ants = [Ant() for _ in range(8)]
    food = set()
    stored = 0
    day = 0
    for _ in range(15):
        drop_food(food)
    try:
        while True:
            day += 1
            stored = tick(ants, food, stored)
            draw(ants, food, stored, day)
            time.sleep(0.2)
    except KeyboardInterrupt:
        print("\nThe colony goes to sleep. Bye!")


if __name__ == "__main__":
    main()
