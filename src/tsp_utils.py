import pandas as pd
import numpy as np

#Distance matrix function

df = pd.read_csv("../Data/example.csv") 
df.head()

coordinates = df[["X","Y"]].to_numpy() 

differences = ( 
    coordinates[:, np.newaxis, :] -
    coordinates[np.newaxis, :, :]
)

distance_matrix = np.sqrt( 
    np.sum(differences ** 2, axis=2) 
)

print("Distance matrix:", distance_matrix.shape)

print(pd.DataFrame(distance_matrix, index=df["City"], columns=df["City"]).round(2)) 

assert distance_matrix.shape == (50,50)
assert np.allclose(np.diag(distance_matrix),0) 
assert np.allclose(distance_matrix, distance_matrix.T) 

print("Distance between City 1 and City 2:", round(distance_matrix[0, 1],2)) 
print("\nChecks passed")

##End

def calculate_route_distance(route, distance_matrix):
    total_distance = 0 

    for i in range(len(route)):
        current_city = route[i] 
        next_city = route[(i + 1) % len(route)] 

        total_distance += distance_matrix[ 
            current_city, next_city
        ]

    return total_distance