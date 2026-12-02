from csp import *


def func(X, x, Y, y):
    if x == y:
        return False
    if abs(X-Y) == abs(x-y):
        return False
    else:
        return True


def domain_f(n):
    dict = {}
    for i in range(n):
        if i not in dict:
            dict[i] = [j for j in range(n)]
    return dict


def neighbour_f(n):
    dict={}
    for i in range(n):
        if i not in dict:
            dict[i] = [j for j in range(n)]
            dict[i].remove(i)
    return dict


# 3-queen-problem (unsolvable)
csp1 = CSP(variables=[j for j in range(3)],
           domains=domain_f(3),
           neighbors=neighbour_f(3),
           constraints=func)

print('3 queen problem')
print(f'Backtracking solution: {backtracking_search(csp1)}')
print(f'Num of assignments: {csp1.nassigns}')

# 8-queen-problem with backtracking
csp1 = CSP(variables=[j for j in range(8)],
           domains=domain_f(8),
           neighbors=neighbour_f(8),
           constraints=func)

print('\n8 queen problem')
print(f'Backtracking solution: {backtracking_search(csp1)}')
print(f'Num of assignments: {csp1.nassigns}')

# 8-queen-problem with AC3 and backtracking
csp1 = CSP(variables=[j for j in range(8)],
           domains=domain_f(8),
           neighbors=neighbour_f(8),
           constraints=func)

print('\n8 queen problem with AC3')
print(f"Backtracking solution: {backtracking_search(csp1, order_domain_values=lcv, select_unassigned_variable=mrv, inference=mac)}")
print(f'Num of assignments: {csp1.nassigns}')

# 100-queen-problem
# csp1 = CSP(variables=[j for j in range(100)],
#            domains=domain_f(100),
#            neighbors=neighbour_f(100),
#            constraints=func)
#
# print('\n100 queen problem with AC3')
# print(f"Backtracking solution: {backtracking_search(csp1, order_domain_values=lcv, select_unassigned_variable=mrv, inference=mac)}")
# print(f'Num of assignments: {csp1.nassigns}')
