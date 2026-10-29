graph={
    "S": [("A", 1), ("B", 4)],
    "A": [("C", 2)],
    "B": [("G", 5)],
    "C": [("G", 3)],
    "G": []
}
visited=[]
queue=[(0, "S")]
def ucs(node):
    while queue:
        queue.sort()
        cost, temp=queue.pop(0)
        if temp not in visited:
            print(queue, visited)
            visited.append(temp)
            if temp=="G":
                break
        for child, weight in graph[temp]:
            queue.append((cost+weight, child))
ucs("S")
print(queue, visited)