class Graph:
    def __init__(self,vc=5):
        self.vcount = vc
        self.adjmatrix = [[0]*vc for i in range(vc) ]
    def add_edge(self,u,v,weight =1 ):
        if 0<=u<self.vcount and 0<=v<self.vcount :
            self.adjmatrix[u][v] = weight
            self.adjmatrix[v][u] = weight
        else:
            print("Invalid Matrix !!")
    def delete_edge(self,u,v):
        if 0<=u<self.vcount and 0<=v<self.vcount :
            self.adjmatrix[u][v] = 0
            self.adjmatrix[v][u] = 0
        else:
            print("Invalid Matrix !!")
    def has_edge(self,u,v):
        if 0<=u<self.vcount and 0<=v<self.vcount :
            return self.adjmatrix[u][v] != 0
        else:
            print("Invalid Matrix !!")
    def printAdjmatrix(self):
        for i in self.adjmatrix:
            print(" ".join(map(str,i)))
g = Graph()
g.add_edge(1,2)
g.add_edge(1,4)
g.add_edge(3,2)
g.add_edge(1,4)
g.add_edge(3,0)
g.printAdjmatrix()
