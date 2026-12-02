from search import Problem, Trial_Error


class Cup3(Problem):
    def __init__(self):
        """The constructor specifies the initial state, and possibly a goal
        state, if there is a unique goal. Your subclass's constructor can add
        other arguments."""

        super().__init__((5,0,0),[(4,1,0),(4,0,1)])
        self.H = [{0,1,2,3,4,5},{0,1,2,3},{0,1,2}]

    def actions(self, state):
        """Return all the actions that can be executed in the given
        state"""
        acts = []

        for i in range(1,4):
            for j in range(1,4):
                if i != j:
                    if state[i - j] != 0 and state[j - i] < max(self.H[j-1]):
                        acts.append(f"o {i} {j}")
        return acts

    def result(self, state, action):
        """Return the state that results from executing the given
        action in the given state. Assume that the action is one of
        self.actions(state)."""

        i,j = action.split(" ")[1:]
        i,j = int(i), int(j)
        new_state = list(state)
        m = min(state[i-1], max(self.H[j-1])-state[j-1])

        for k in range(1,4):
            if k == j:
                new_state[k-1] += m
            elif k == i:
                new_state[k-1] -= m
        return tuple(new_state)


def main():
    c = Cup3()
    print(c.actions((5, 0, 0)))

    print(Trial_Error(c))


main()
