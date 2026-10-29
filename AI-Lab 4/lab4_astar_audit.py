#task3: deliberately change one heuristic value
graph={
    "S": [("A", 1), ("B", 4)],
    "A": [("C", 2)],
    "B": [("G", 5)],
    "C": [("G", 3)],
    "G": []
}
h={"S": 5, "A": 4, "B": 4, "C": 10, "G": 0}
visited=[]
queue=[(h["S"], 0, "S")]
def astar(node):
    while queue:
        queue.sort()
        f, cost, temp=queue.pop(0)
        visited.append(temp)
        if temp=="G":
            break
        for child, weight in graph[temp]:
            g=cost+weight
            queue.append((g+h[child], g, child))
astar("S")
print(queue, visited)
print("Final Path:", visited)