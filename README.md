# Ant Colony Optimization

Three applied computational-intelligence experiments recovered from my original course notebooks. The scripts use pheromone evaporation and reinforcement of promising solutions, not exact optimization. AI-assisted notebook completion and portfolio packaging are disclosed; code was extracted and minimally adapted for reproducible, non-interactive execution.

| Experiment | Description |
| --- | --- |
| Traveling salesperson | Probabilistic tour generation on a four-city weighted graph |
| Course scheduling | Search for assignments minimizing professor, time, capacity and overlap conflicts |
| Warehouse routing | Weighted graph path planning with pheromone-guided search |

## Run
```bash
python -m pip install -r requirements.txt
python traveling_salesperson.py
python course_scheduling.py
python warehouse_path.py
python -m unittest discover -s tests
```

## Results and limitations

With seed 42, the original four-city example produced a tour of length 13. The course scheduler returned 3 conflicts after 30 iterations with 10 ants; this is a heuristic result, **not** a feasible conflict-free timetable or an optimality guarantee. Both were actually run locally during portfolio preparation. The original warehouse route cost was 13 in GitHub CI, versus an exact shortest-path cost of 10. A 20% uniform exploration component was added to prevent early pheromone lock-in. CI compares the revised result with the exact shortest path. All examples are small synthetic instances, not production-scale benchmarks.
