# CMPS 2200 Assignment 6
## Answers

**Name:**_________________________


Place all written answers from `assignment-06.md` here for easier grading.


**1. Shortest shortest paths**

- **1b. (2 pts)** Work and span of `shortest_shortest_path`
    Work and span are both O(|E| log |V|). Each edge gets pushed onto the heap at most once, each heap operation is O(log |V|), and every step depends on the one before it.

**3. Improving Dijkstra**

- **3a. (4 pts)** What is the maximum depth of a $d$-ary heap?
    O(log_d n). The root level has 1 node, the next has d, then d², and so on, so level i has d^i nodes. A heap of depth h holds about d^h nodes, and setting d^h = n gives h = log_d n. Since the heap stays almost complete (every level is full except maybe the last), the depth can't be more than that.



- **3b. (4 pts)** What is the work done by
`delete-min` and `insert` operations in a $d$-ary heap?
    Insert is O(log_d n). The new element goes in as the last leaf and swaps upward, and at each level it only gets compared with its parent, so it's O(1) per level over log_d n levels.

    Delete-min is O(d log_d n). The last leaf moves to the root and swaps downward, but at each level we have to look at all d children to find the smallest one to swap with. That's O(d) per level over log_d n levels.


- **3c. (5 pts)** What is the work done by Dijkstra's algorithm using a $d$-ary heap?
    O(|V| · d log_d |V| + |E| log_d |V|). Dijkstra's removes each vertex from the heap once, so there are |V| delete-mins at O(d log_d |V|) each. It can insert once for every edge, so there are up to |E| inserts at O(log_d |V|) each. Adding those two parts gives the bound.

- **3d. (6 pts)** What value of $d$ yields an overall running time of $O(|E|)$?
    Pick d = |V|^ε.

    Then log_d |V| = log |V| / log |V|^ε = 1/ε, which is a constant since ε is fixed. Plugging into 3c:

    Delete-min part: |V| · d · log_d |V| = |V| · |V|^ε · (1/ε) = (1/ε)|V|^(1+ε) = O(|E|), since |E| = |V|^(1+ε).
    Insert part: |E| · log_d |V| = |E| · (1/ε) = O(|E|).
    
    Both parts are O(|E|), so the total running time is O(|E|).

**4. Spanning trees**

- **4a. (3 pts)** Is a solution to MST guaranteed to be a solution to MMET?
    Yes. Say an MST T has a heaviest edge e, and some other tree T′ has all its edges lighter than e. Removing e splits T into two pieces, and T′ has to connect them with an edge lighter than e. Swapping that edge in for e gives a tree lighter than T, which can't happen since T is an MST.

- **4b. (3 pts)** Describe algorithm for next best MST.
    For each edge e in the MST, remove e from the graph and find the MST of what's left. Out of those n − 1 trees, return the one with the smallest total weight. The second-best tree has to be missing at least one MST edge, so this covers every option.

- **4c. (2 pts)** What is the work of your algorithm?
    O(|V| |E| log |V|), since we run an O(|E| log |V|) MST algorithm n − 1 times.
