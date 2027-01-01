import numpy as np
import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

np.random.seed(42)

G=nx.Graph()
edges=[
(0,1,2),(0,2,4),(1,2,1),(1,3,7),(2,3,3),
(2,4,5),(3,5,1),(4,5,2),(4,6,4),(5,6,3)
]
for u,v,w in edges:
    G.add_edge(u,v,weight=w)

pos=nx.spring_layout(G,seed=42)
nx.draw(G,pos,with_labels=True,node_color='lightblue')
labels=nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G,pos,edge_labels=labels)
plt.show()

alpha=1
beta=2
rho=0.3
Q=100
ants=20
iterations=50

nodes=list(G.nodes())
n=len(nodes)
pheromone={(u,v):1.0 for u,v in G.edges()}
pheromone.update({(v,u):1.0 for u,v in G.edges()})

def construct_path(start,goal):
    path=[start]
    current=start
    visited={start}
    while current!=goal:
        nbrs=[x for x in G.neighbors(current) if x not in visited]
        if not nbrs:
            return None,np.inf
        probs=[]
        for j in nbrs:
            tau=pheromone[(current,j)]**alpha
            eta=(1/G[current][j]['weight'])**beta
            probs.append(tau*eta)
        probs=np.array(probs)
        probs/=probs.sum()
        # Keep exploration alive instead of locking into an early route.
        probs=0.8*probs+0.2/len(nbrs)
        nxt=np.random.choice(nbrs,p=probs)
        visited.add(nxt)
        path.append(nxt)
        current=nxt
    cost=sum(G[path[i]][path[i+1]]['weight'] for i in range(len(path)-1))
    return path,cost

best=None
best_cost=np.inf
history=[]

for _ in range(iterations):
    for k in list(pheromone):
        pheromone[k]*=(1-rho)
    for _ in range(ants):
        p,c=construct_path(0,6)
        if p is None: continue
        if c<best_cost:
            best_cost=c
            best=p
        dep=Q/c
        for i in range(len(p)-1):
            pheromone[(p[i],p[i+1])]+=dep
            pheromone[(p[i+1],p[i])]+=dep
    history.append(best_cost)

print(best,best_cost)

plt.plot(history)
plt.xlabel("Iteration")
plt.ylabel("Best Cost")
plt.title("ACO Convergence")
plt.grid(True)
plt.show()

colors=['red' if i in best else 'lightblue' for i in G.nodes()]
nx.draw(G,pos,with_labels=True,node_color=colors)
nx.draw_networkx_edge_labels(G,pos,edge_labels=labels)
path_edges=list(zip(best[:-1],best[1:]))
nx.draw_networkx_edges(G,pos,edgelist=path_edges,width=3,edge_color='red')
plt.title("Best Path Found")
plt.show()
