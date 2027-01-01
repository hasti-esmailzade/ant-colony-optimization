import numpy as np
np.random.seed(42)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

cities = ["A", "B", "C", "D"]
n = len(cities)

distances = np.array([
    [0, 1, 6, 5],
    [1, 0, 3, 8],
    [6, 3, 0, 4],
    [5, 8, 4, 0]
])

heuristic = 1 / (distances + 1e-10)
np.fill_diagonal(heuristic, 0)
pheromone = np.ones_like(distances, dtype=float)
np.fill_diagonal(pheromone, 0)

n_ants = 4
alpha = 1
beta = 2
ro = 0.1
Q = 100

def tour_length(tour):
    return sum(distances[tour[i], tour[(i+1)%n]] for i in range(n))

def construct_solution(pheromone, heuristic, alpha, beta):
    tour=[]
    unvisited=list(range(n))
    current=np.random.choice(unvisited)
    tour.append(current); unvisited.remove(current)
    while unvisited:
        vals=np.array([(pheromone[current,j]**alpha)*(heuristic[current,j]**beta) for j in unvisited],float)
        probs=vals/vals.sum() if vals.sum()>0 else np.ones(len(unvisited))/len(unvisited)
        nxt=np.random.choice(unvisited,p=probs)
        tour.append(nxt); unvisited.remove(nxt); current=nxt
    return tour

def update_pheromone(pheromone,tours,lengths,Q,ro):
    pheromone*= (1-ro)
    for tour,L in zip(tours,lengths):
        d=Q/L
        for i in range(n):
            a,b=tour[i],tour[(i+1)%n]
            pheromone[a,b]+=d; pheromone[b,a]+=d

tours = [construct_solution(pheromone, heuristic, alpha, beta) for _ in range(n_ants)]
lengths = [tour_length(t) for t in tours]
update_pheromone(pheromone, tours, lengths, Q, ro)

best_idx = np.argmin(lengths)
print("Best tour:", [cities[i] for i in tours[best_idx]])
print("Tour length:", lengths[best_idx])
