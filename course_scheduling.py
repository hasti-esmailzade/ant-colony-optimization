import numpy as np
np.random.seed(42)

classes = [f'C{i+1}' for i in range(12)]
professors = {
    'C1': 'P1', 'C2': 'P1',
    'C3': 'P2', 'C4': 'P2',
    'C5': 'P3', 'C6': 'P3',
    'C7': 'P4', 'C8': 'P4',
    'C9': 'P5', 'C10': 'P5',
    'C11': 'P6', 'C12': 'P6'
}
timeslots = [f'T{i+1}' for i in range(6)]
n_classes = len(classes)
n_times = len(timeslots)
max_classes_per_time = 3

# Professors availability (each can only teach in some time slots)
availability = {
    'P1': [0, 1, 2],
    'P2': [1, 2, 3],
    'P3': [2, 3, 4],
    'P4': [0, 4, 5],
    'P5': [0, 2, 5],
    'P6': [1, 3, 5]
}

# Class pairs that cannot overlap (students overlap)
cannot_overlap = [('C1', 'C3'), ('C4', 'C6'), ('C2', 'C8'), ('C5', 'C10'), ('C7', 'C11')]

pheromone = np.ones((n_classes,n_times),float)
heuristic = np.ones((n_classes,n_times),float)

def construct_solution(pheromone,heuristic,alpha=1,beta=2):
    s=[]
    for c in range(n_classes):
        w=(pheromone[c]**alpha)*(heuristic[c]**beta)
        p=w/w.sum()
        s.append(np.random.choice(n_times,p=p))
    return s

def evaluate_conflicts(schedule):
    conflicts=0
    tt={t:[] for t in range(n_times)}
    for i,t in enumerate(schedule): tt[t].append((classes[i],professors[classes[i]]))
    for t,it in tt.items():
        if len(it)>max_classes_per_time: conflicts+=len(it)-max_classes_per_time
        ps=[p for _,p in it]
        from collections import Counter
        for c in Counter(ps).values():
            if c>1: conflicts+=c-1
        for cls,p in it:
            if t not in availability[p]: conflicts+=1
        clses=[c for c,_ in it]
        for a,b in cannot_overlap:
            if a in clses and b in clses: conflicts+=1
    return conflicts

def update_pheromone(pheromone,solutions,scores,rho=0.1,Q=100):
    pheromone*=1-rho
    for sol,sc in zip(solutions,scores):
        dep=Q/(1+sc)
        for c,t in enumerate(sol): pheromone[c,t]+=dep

n_ants=10;n_iter=30;best_sol=None;best_score=float("inf");history=[]
for _ in range(n_iter):
    sols=[construct_solution(pheromone,heuristic) for _ in range(n_ants)]
    scores=[evaluate_conflicts(s) for s in sols]
    i=int(np.argmin(scores))
    if scores[i]<best_score: best_score=scores[i]; best_sol=sols[i]
    update_pheromone(pheromone,sols,scores)
    history.append(best_score)

print("Best schedule with minimum conflicts:")
for i, time in enumerate(best_sol):
    print(f"Class {classes[i]} → Time {timeslots[time]}")
print("Total conflicts:", best_score)


