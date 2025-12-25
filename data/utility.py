from data.objects import*

def read_instance(name: str) -> Instance:
    """
    Read all the parameters for the instance and return them
    """
    instance = Instance()
    
    with open(name, 'r') as file:
        lines = file.readlines()
        # Parse the lines to populate the instance attributes
        # Example parsing logic (to be replaced with actual logic):
        for line in lines:
            key, value = line.strip().split(':')
            setattr(instance, key, value)

    return instance

def save_solution(solution: Solution, filename: str):
    """
    Save the given solution to a file
    """
    pass