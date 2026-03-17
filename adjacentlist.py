class Graph:
    def __init__(self, vc):
        self.vcount = vc
        self.adjlist = {v: [] for v in range(vc)}

    def add_edge(self, u, v, w=1):
        if 0 <= u < self.vcount and 0 <= v < self.vcount:
            self.adjlist[u].append((v, w))
            self.adjlist[v].append((u, w))    
        else:
            print("Invalid !!")

    def remove_edge(self, u, v):
        if 0 <= u < self.vcount and 0 <= v < self.vcount:
            self.adjlist[u] = [(vertex, w) for (vertex, w) in self.adjlist[u] if vertex != v]
            self.adjlist[v] = [(vertex, w) for (vertex, w) in self.adjlist[v] if vertex != u]
        else:
            print("Invalid !!")

    def has_edge(self, u, v):
        if 0 <= u < self.vcount and 0 <= v < self.vcount:
            return any(vertex == v for (vertex, w) in self.adjlist[u])
        else:
            print("Invalid !!")
            return False
    def printlist(self):
        for v,i in self.adjlist.items():
            print("V",v,":",i)
g = Graph(5)
g.add_edge(1,2)
g.add_edge(3,2)
g.add_edge(1,3)
g.add_edge(4,2)
g.add_edge(4,3)
g.printlist()

