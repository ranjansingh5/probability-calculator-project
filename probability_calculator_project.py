import random
import copy

class Hat:
    def __init__(self, **balls):
        """
        balls example: {'red': 2, 'blue': 1}
        contents -> ['red', 'red', 'blue']
        """
        self.contents = []

        for color, count in balls.items():
            self.contents.extend([color] * count)

    def draw(self, num_balls):
        """
        Draw balls randomly without replacement.
        If num_balls > available balls, return all balls.
        """
        if num_balls >= len(self.contents):
            drawn_balls = self.contents.copy()
            self.contents.clear()
            return drawn_balls

        drawn_balls = random.sample(self.contents, num_balls)

        # Remove drawn balls from contents
        for ball in drawn_balls:
            self.contents.remove(ball)

        return drawn_balls


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    """
    Perform experiments to estimate probability.
    """
    success_count = 0

    for _ in range(num_experiments):
        # Copy the hat for each experiment
        hat_copy = copy.deepcopy(hat)

        drawn = hat_copy.draw(num_balls_drawn)

        # Count the drawn balls
        drawn_count = {}
        for ball in drawn:
            drawn_count[ball] = drawn_count.get(ball, 0) + 1

        # Check if drawn meets expected requirement
        success = True
        for color, count in expected_balls.items():
            if drawn_count.get(color, 0) < count:
                success = False
                break

        if success:
            success_count += 1

    return success_count / num_experiments


# Example usage:

hat = Hat(black=6, red=4, green=3)

probability = experiment(
    hat=hat,
    expected_balls={'red': 2, 'green': 1},
    num_balls_drawn=5,
    num_experiments=2000
)

print(probability)
