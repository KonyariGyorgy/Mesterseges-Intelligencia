import math
from search import Problem


class Hanoi(Problem):
    def __init__(self):
        super().__init__(({1,2,3}, set(), set()), [(set(), set(), {1,2,3})])

    def actions(self, state):
        acts = []

        for i in range(1,4):
            for j in range(1,4):
                if i != j:
                    for k in range(1,4):
                        if k == min(state[i-1].union({4})) and k < min(state[j-1].union({4})):
                            acts.append(f"o {i} {j} {k}")

        return acts

    def result(self, state, action):
        i, j, k = action.split(' ')[1:]
        i, j, k = int(i), int(j), int(k)

        new_state = list(state)

        for l in range(1,4):
            if l == j:
                new_state[l-1] = state[l-1].union({k})
            elif l == i:
                new_state[l-1] = state[l-1].difference({k})

        return tuple(new_state)

def main():
    h = Hanoi()




main()
