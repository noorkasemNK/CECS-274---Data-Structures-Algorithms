from Interfaces import Graph, List
from ArrayList import ArrayList
from ArrayQueue import ArrayQueue
from ArrayStack import ArrayStack
import numpy as np


class AdjacencyMatrix(Graph):

    def __init__(self, n: int, dtype=ArrayList):
        self.n = n
        self.adj = np.zeros((self.n, self.n), dtype=int)
        self.dtype = dtype

    def add_edge(self, i: int, j: int):
        """
        adds a directed edge from node i to node j
        :param i: int type; index of node i
        :param j: int type; index of node j
        :raises: IndexError if i < 0 or j < 0
                 or i >= number of nodes or j >= number of nodes
        """
        if i < 0 or j < 0 or i >= self.n or j >= self.n:
            raise IndexError(f"Index out of bounds: i={i}, j={j}, n={self.n}")
        self.adj[i][j] = 1

    def remove_edge(self, i: int, j: int):
        """
        removes the directed edge from node i to node j,
        if it exists in the graph.  Returns true if
        edge was removed, false otherwise
        :param i: int type; index of node i
        :param j: int type; index of node j
        :raises: IndexError if i < 0 or j < 0
                 or i >= number of nodes or j >= number of nodes
        :returns: bool type; true if the edge (i, j) was removed, false otherwise.
        """
        if i < 0 or j < 0 or i >= self.n or j >= self.n:
            raise IndexError(f"Index out of bounds: i={i}, j={j}, n={self.n}")

        if self.adj[i][j] == 1:
            self.adj[i][j] = 0
            return True
        return False

    def has_edge(self, i: int, j: int) -> bool:
        """
        determines if the directed edge from node i to node j
        exists in the graph.  Returns true if edge (i, j) exists,
        false otherwise.
        :param i: int type; index of node i
        :param j: int type; index of node j
        :raises: IndexError if i < 0 or j < 0
                 or i >= number of nodes or j >= number of nodes
        :returns: bool type; true if the edge (i, j) exists, false otherwise.
        """
        if i < 0 or j < 0 or i >= self.n or j >= self.n:
            raise IndexError(f"Index out of bounds: i={i}, j={j}, n={self.n}")
        return self.adj[i][j] == 1

    def out_edges(self, i) -> List:
        """
        returns a List of node indices that are targets
        of the node at index i, i.e., a List of all nodes j
        such that (i, j) is an edge in the graph
        :param i: int type; index of source node
        :raises: IndexError if i < 0 or i >= number of nodes
        :returns: List subclass type; either an ArrayList or DLList
                  as specified by the attribute 'dtype'
        """
        if i < 0 or i >= self.n:
            raise IndexError(f"Index out of bounds: i={i}, n={self.n}")

        out_list = self.dtype()
        for j in range(self.n):
            if self.adj[i][j] == 1:
                out_list.append(j)
        return out_list

    def in_edges(self, j) -> List:
        """
        returns a List of node indices that are sources
        of the node at index j, i.e., a List of all nodes i
        such that (i, j) is an edge in the graph
        :param j: int type; index of targe node
        :raises: IndexError if i < 0 or i >= number of nodes
        :returns: List subclass type; either an ArrayList or DLList
                  as specified by the attribute 'dtype'
        """
        if j < 0 or j >= self.n:
            raise IndexError(f"Index out of bounds: j={j}, n={self.n}")

        in_list = self.dtype()
        for i in range(self.n):
            if self.adj[i][j] == 1:
                in_list.append(i)
        return in_list

    def bfs(self, r: int):
        """
        returns a List of the node indices of the graph as they are
        traversed using Breadth-First Search Traversal beginning at
        the node at index r
        :param r: int type; the index of the source node
        :returns: List subclass type; ArrayList or DLList as specified by
                  the attribute 'dtype'
        """
        visited = [False] * self.n
        traversal = self.dtype()
        q = ArrayQueue()

        q.add(r)
        visited[r] = True

        while q.size() > 0:
            i = q.remove()
            traversal.append(i)


            for j in range(self.n):
                if self.adj[i][j] == 1 and not visited[j]:
                    visited[j] = True
                    q.add(j)

        return traversal

    def dfs(self, r: int):
        """
        returns a List of the node indices of the graph as they are
        traversed using Depth-First Search Traversal beginning at
        the node at index r
        :param r: int type; the index of the source node
        :returns: List subclass type; ArrayList or DLList as specified by
                  the attribute 'dtype'
        """
        visited = [False] * self.n
        traversal = self.dtype()
        s = ArrayStack()

        s.push(r)

        while s.size() > 0:
            i = s.pop()
            if not visited[i]:
                visited[i] = True
                traversal.append(i)


                for j in range(self.n-1,-1,-1):
                    if self.adj[i][j] == 1 and not visited[j]:
                        s.push(j)

        return traversal

    def size(self):
        """
        returns the number of nodes in the graph
        :returns: int type;
        """
        return self.n

    def __str__(self):
        s = ""
        for i in range(0, self.n):
            s += f"{i}:  {self.adj[i]}\n"
        return s