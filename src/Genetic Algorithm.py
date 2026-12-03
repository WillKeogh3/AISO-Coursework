import numpy as np
from tsp_utils import calculate_route_distance

def create_initial_routes(number_of_cities, routes_size, rng): 
    routes = []

    for _ in range(routes_size):
        route = rng.permutation(number_of_cities)
        routes.append(route)

    return routes

def evaluate_route(routes, distance_matrix): 
    fitness_scores = [] 

    for route in routes:
        distance = calculate_route_distance(route, distance_matrix)
        fitness_scores.append(distance)
    return np.array(fitness_scores) 

def tournament_selection(routes, fitness_scores, rng, tournament_size = 3):
    tournament_indices = rng.choice( 
        len(routes), 
        size = tournament_size,
        replace = False
    )

    best_index = tournament_indices[np.argmin(fitness_scores[tournament_indices])] 
    return routes[best_index].copy()

def order_crossover(parent1, parent2, rng):

    number_of_cities = len(parent1)
    point1, point2 = sorted(
        rng.choice(number_of_cities, size=2, replace=False)
    )
    child = np.full(number_of_cities, -1) 
    child[point1:point2 + 1] = parent1[point1:point2 + 1] 

    existing_cities = set(child[point1:point2 + 1])

    remaining_cities = [
        city for city in parent2 if city not in existing_cities 
    ]
    empty_positions = [
        i for i in range(number_of_cities) if child[i] == -1 
    ]
    for position, city in zip(empty_positions, remaining_cities):
        child[position] = city

    return child

def swap_mutation(route, rng):
    mutated_route = route.copy() 

    city_a, city_b = rng.choice(
        len(route), size = 2,replace = False 
    )

    mutated_route[city_a], mutated_route[city_b] = (
        mutated_route[city_b], mutated_route[city_a] 
    )

    return mutated_route

def genetic_algorithm( 
    distance_matrix,
    route_size=50,
    number_of_gen=500,
    tournament_size=3,
    mutation_rate=0.1,
    elite_size=1,
    seed=None
):

    rng = np.random.default_rng(seed)
    routes = create_initial_routes(len(distance_matrix),route_size,rng) 
    best_route = None
    best_distance = float("inf")
    history = [] 

    for gen in range(number_of_gen): 
        fitness_scores = evaluate_route(routes, distance_matrix) 
        best_index = np.argmin(fitness_scores) 
        
        if fitness_scores[best_index] < best_distance:
            best_distance = fitness_scores[best_index]
            best_route = routes[best_index].copy() 

        history.append(best_distance) 

        new_routes = [
            routes[i].copy()
            for i in np.argsort(fitness_scores)[:elite_size]] 

        while len(new_routes) < route_size: 

            parent1 = tournament_selection(routes, fitness_scores, rng, tournament_size)
            parent2 = tournament_selection(routes, fitness_scores, rng, tournament_size)
            child = order_crossover(parent1, parent2, rng) 
            
            if rng.random() < mutation_rate: 
                child = swap_mutation(child, rng)
            new_routes.append(child)

        routes = new_routes
     
    return best_route, best_distance, history