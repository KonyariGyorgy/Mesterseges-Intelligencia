from search import Problem, Trial_Error

def convert_tuple_to_list(matrix):
    return [list(row) for row in matrix]

def convert_list_to_tuple(matrix):
    return tuple([tuple(row) for row in matrix])

class NQueensProblem(Problem):
    def __init__(self,n):
        self.n = n
        li = []
        for i in range(self.n):
            row_li = []
            for j in range(self.n):
                row_li.append(0)
            li.append(tuple(row_li))
        init_state = tuple(li)

        super().__init__(init_state)

    def actions(self, state):
        acts = []
        for i in range(1,self.n+1):
            for j in range(1,self.n+1):
                if state[i-1][j-1] == 0:
                    acts.append(f"o {i} {j}")
        return acts


    def result(self, state, action):
        i, j = [int(x) for x in action.split(" ")[1:]]
        new_state = convert_tuple_to_list(state)

        for k in range(1,self.n+1):
            for l in range(1,self.n+1):
                if i == k and l == j:
                    new_state[k-1][l-1] = 1
                elif i == k or l == j or abs(i-k) == abs(j-l):
                    new_state[k - 1][l - 1] = 2

        return convert_list_to_tuple(new_state)



    def goal_test(self, state):
        queen_cnt = 0

        for i in range(self.n):
            for j in range(self.n):
                if state[i][j] == 1:
                    queen_cnt += 1


        return queen_cnt == self.n

def print_matrix(matrix):
    for row in matrix:
        print(row)

class Node:
    def __init__(self, state, parent):
        self.state = state
        self.parent = parent

    def expand(self, problem):
        children = []
        actions = problem.actions(self.state)
        for action in actions:
            children.append(Node(problem.result(self.state, action), self))
        return children



def breadth_first_tree_search_plain(problem):
    frontier = [problem.initial]

    while frontier:
        selected = frontier.pop(0)

        if problem.goal_test(selected):
            print("Megvan a megoldas")
            return selected

        children = []
        actions = problem.actions(selected)

        for action in actions:
            children.append(problem.result(selected, action))

        frontier.extend(children)

    print("Nincs megoldas")
    return None

def breadth_first_tree_search(problem):
    frontier = [Node(problem.initial, None)]

    while frontier:
        selected_node = frontier.pop(0)
        explored.add(selected_node.state)
        if problem.goal_test(selected_node.state):
            return selected_node
        frontier.extend(child for child in selected_node.expand((problem) if child.state not in explored))



def main():
    nq = NQueensProblem(4)

    #test_state = ((0,0,0,0),
       #           (0,0,0,0),
      #            (0,0,0,0),
     #             (0,0,0,0))

    #print(len(nq.actions(test_state)))

    #nq.result(test_state, "o 2 2")

    #print(nq.goal_test(test_state))

    result_state = breadth_first_tree_search(nq)
    print_matrix(result_state)

    result_path = [result_node.state]
    selected = result_node
    while selected.parent:
        selected = selected.parent
        result_path.append(selected.state)
    result_path = result_path[::-1]

    for state in result_path:
        print_matrix(state)
        print



main()
