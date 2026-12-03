import numpy as np
from tsp_utils import calculate_route_distance


def generate_neighbour(route, rng): 

    neighbour = route.copy()
    city_1, city_2 = rng.choice(len(route), size = 2, replace = False) 

    neighbour[city_1], neighbour[city_2] = ( 
        neighbour[city_2],
        neighbour[city_1]
    )

    return neighbour

def simulated_annealing(  
    distance_matrix,
    initial_temperature = 1000, 
    cooling_rate = 0.999,
    iterations = 10000,
    seed = None 
):

    rng = np.random.default_rng(seed) 
    current_route = rng.permutation(len(distance_matrix)) 

    current_distance = calculate_route_distance(
        current_route,
        distance_matrix
    )

    best_route = current_route.copy() 
    best_distance = current_distance
    temperature = initial_temperature 
    history = [] 

    for iteration in range(iterations):
        neighbour = generate_neighbour(current_route, rng) 

        neighbour_distance = calculate_route_distance( 
            neighbour,
            distance_matrix
        )

        change = neighbour_distance - current_distance

        if change < 0 or rng.random() < np.exp(-change / temperature): 
            current_route = neighbour
            current_distance = neighbour_distance

        if current_distance < best_distance: 
            best_route = current_route.copy()
            best_distance = current_distance

        history.append(best_distance) 
        temperature *= cooling_rate

    return best_route, best_distance, history