


class Score():
    def __init__(self):
        self.score = 0
        self.score_plus_1()

    def score_plus_1(self):
        self.score += 1

x = Score()
x.score_plus_1()

print(x.score)