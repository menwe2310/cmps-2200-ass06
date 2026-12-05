from collections import deque
from heapq import heappush, heappop 

def shortest_shortest_path(graph, source):
    """
    Params: 
      graph.....a graph represented as a dict where each key is a vertex
                and the value is a set of (vertex, weight) tuples (as in the test case)
      source....the source node
      
    Returns:
      a dict where each key is a vertex and the value is a tuple of
      (shortest path weight, shortest path number of edges). See test case for example.
    """
    ### TODO
    result = {}
    frontier = [(0, 0, source)]          # (weight, number of edges, node)
    while frontier:
        dist, edges, node = heappop(frontier)
        if node in result:
            continue
        result[node] = (dist, edges) # first time we pop a node, that's its shortest shortest path
        for neighbor, w in graph[node]:
            if neighbor not in result:
                heappush(frontier, (dist + w, edges + 1, neighbor))
    return result

def bfs_path(graph, source):
    """
    Returns:
      a dict where each key is a vertex and the value is the parent of 
      that vertex in the shortest path tree.
    """
    ###TODO
    parents = {}
    visited = set([source])
    frontier = deque([source])
    while frontier:
        node = frontier.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node      
                frontier.append(neighbor)
    return parents
    
def get_path(parents, destination):
    """
    Returns:
      The shortest path from the source node to this destination node 
      (excluding the destination node itself). See test_get_path for an example.
    """
    ###TODO
    path = ""
    node = destination
    while node in parents:                   
        node = parents[node]
        path = node + path
    return path
