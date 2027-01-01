import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ExampleTests(unittest.TestCase):
    def run_example(self, filename):
        return subprocess.check_output([sys.executable, str(ROOT / filename)], text=True)
    def test_tsp(self):
        self.assertIn("Tour length: 13", self.run_example("traveling_salesperson.py"))
    def test_scheduling(self):
        self.assertIn("Total conflicts: 3", self.run_example("course_scheduling.py"))
    def test_warehouse(self):
        import networkx as nx
        import runpy
        ns = runpy.run_path(str(ROOT / "warehouse_path.py"))
        self.assertEqual(ns["best_cost"], nx.shortest_path_length(ns["G"], 0, 6, weight="weight"))
