
from data.objects import Instance, Parameters
from data.utility import*
from metaheuristic.algorithm import Algorithm
from milp.milp import milp_model

def main():
    # 1) Read the instance to execute
    name = "instances/instance1.txt"
    instance = read_instance(name)

    # ---> In case you solve the MILP formulation follow steps 2.a
    # 2.a) Define and solve the MILP model
    milp_model(instance)

    # ---> In case you solve the metaheuristic follow steps 2.b
    # 2.b) Define parameters for metaheruistic and read them
    params = Parameters() # here you fill the parameters in
    algorithm = Algorithm(instance, params)
    
    # Execute the metaheuristic
    algorithm.execute()

    # Save the best solution found
    save_solution(algorithm.best_solution, "solutions/best_solution.txt")

    
# Call the main function
if __name__ == "__main__":
    main()