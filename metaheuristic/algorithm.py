from data.objects import*
from metaheuristic.helpers import*
from metaheuristic.perturbations import*
from metaheuristic.neighborhoods import*
from metaheuristic.initial_solutions import*

class Algorithm:
    # 1) Build constructor
    def __init__(self, instance: Instance, params: Parameters):
        self.instance = instance
        self.params = params
        self.current_solution = None
        self.best_solution = None
        
    # 2) Metaheuristic methods (special functions defined in helpers)
    def execute(self):
        pass
    
    # 3) Neighborhoods

    # 4) Perturbations
    
    pass
