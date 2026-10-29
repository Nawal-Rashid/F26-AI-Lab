#Task 2: Adding a leaf-evaluation counter to both algorithms.
scores=[3, 5, 2, 9, 0, 7, 0, 0]
treeDepth=3
min_count=0
ab_count=0
def minimax(depth, index, isMax):
    global min_count
    if depth == treeDepth:
        min_count += 1
        return scores[index]
    left = minimax(depth + 1, index * 2, not isMax)
    right = minimax(depth + 1, index * 2 + 1, not isMax)
    if isMax:
        return max(left, right)
    return min(left, right)
def alphabeta(currDepth, nodeIndex, isMaxTurn, alpha, beta):
    global ab_count
    if currDepth == treeDepth:
        ab_count += 1
        return scores[nodeIndex]
    if isMaxTurn:
        value=float('-inf')
        for i in range(2):
            value = max(value, alphabeta(currDepth+1, nodeIndex*2+i, False, alpha, beta))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value
    else:
        value=float('inf')
        for i in range(2):
            value=min(value, alphabeta(currDepth+1, nodeIndex*2+i, True, alpha, beta))
            beta=min(beta, value)
            if alpha >= beta:
                break
        return value
print("task 2:")
print("Minimax Value:", minimax(0, 0, True))
print("Minimax Leaves:", min_count)
print("Alpha-Beta Value:", alphabeta(0, 0, True, float('-inf'), float('inf')))
print("Alpha-Beta Leaves:", ab_count)
# Task 3: Reordering the branches and observe how pruning changes while the Minimax value remains the same.
print("Task 3")
scores = [0, 0, 0, 7, 2, 9, 3, 5]
min_count=0
ab_count=0
print("Reordered Minimax Value:", minimax(0, 0, True))
print("Reordered Minimax Leaves:", min_count)
print("Reordered Alpha-Beta Value:", alphabeta(0, 0, True, float('-inf'), float('inf')))
print("Reordered Alpha-Beta Leaves:", ab_count)