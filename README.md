# Travelling Salesperson Problem – AI Search and Optimisation

Video link: https://youtu.be/9so_CwRvWcg

## Project Overview

This project investigates the Travelling Salesperson Problem (TSP) using two optimisation algorithms: **Simulated Annealing (SA)** and a **Genetic Algorithm (GA)**.

The objective is to find a short route that visits every city exactly once before returning to the starting city. The project explores how different search and optimisation techniques perform when solving this problem, comparing their solution quality, execution time, convergence behaviour and scalability.

This project was developed as part of the AI for Search and Optimisation module at the University of the West of England (UWE).

## Algorithms Implemented

### 1. Simulated Annealing

Simulated Annealing is a single-solution optimisation algorithm inspired by the physical process of annealing.

The implementation:
- Starts with a randomly generated route.
- Generates neighbouring routes by swapping two randomly selected cities.
- Accepts improvements to the current route.
- Occasionally accepts worse solutions to help escape local optima.
- Gradually reduces the temperature to decrease the likelihood of accepting worse solutions.
- Records the best route found throughout the search.

### 2. Genetic Algorithm

The Genetic Algorithm is a population-based optimisation approach inspired by natural selection and evolution.

The implementation uses:
- **Representation:** Permutations of city indices.
- **Initial population:** Randomly generated routes.
- **Fitness evaluation:** Total route distance.
- **Selection:** Tournament selection.
- **Crossover:** Order Crossover (OX).
- **Mutation:** Swap mutation.
- **Elitism:** Preserves the best-performing individual between generations.

## Repository Structure

```text
AISO-Coursework/
│
├── Data/
│   └── cities.csv
│
├── Scripts/
│   └── AISO_code_notebook.ipynb
│
├── src/
│   ├── tsp_utils.py
│   ├── Simulated Annealing.py
│   └── Genetic Algorithm.py
│
├── Results/
│   ├── CSVs/
│   ├── PNGs/
│   └── Routes/
│
├── Documentation/
│   ├── AI_Usage_Declaration.md
│   └── Coursework Technical Report.pdf
│
├── README.md
└── .gitignore
```

### Folder Descriptions

| Folder | Description |
|---|---|
| `Data/` | Contains the supplied city dataset. |
| `Scripts/` | Jupyter Notebooks containing data exploration, algorithm experiments and evaluation. |
| `src/` | Reusable Python source code for the algorithms and shared TSP utilities. |
| `Results/CSVs/` | Experimental results, summaries and recorded data. |
| `Results/PNGs/` | Generated graphs and visualisations. |
| `Results/Routes/` | CSV files containing the best routes found. |
| `Documentation/` | My report and the generative AI usage declaration. |

## Dataset

The project uses the supplied `cities.csv` dataset containing 50 cities and their corresponding X and Y coordinates.

Euclidean distance is used to calculate the distance between cities. A distance matrix is generated to store the distances between every pair of cities, allowing the algorithms to evaluate candidate routes.

## Installation and Requirements

The project was developed using Python and Jupyter Notebook.

Required libraries:
- NumPy
- Pandas
- Matplotlib
- SciPy

Install the required dependencies using:

```bash
pip install numpy pandas matplotlib scipy jupyter
```

## Running the Project

1. Clone or download the repository.
2. Open the project directory in VS Code.
3. Ensure the required Python libraries are installed.
4. Open the Jupyter Notebooks inside the `Scripts/` folder.
5. Run the notebooks in numerical order.

The notebooks use relative paths to access the dataset and save experimental results.

The algorithm implementations are stored separately in `src/` can be imported if required.

## Experimental Methodology

Both algorithms were evaluated using repeated independent runs and different problem sizes.

### Repeated Runs

- A minimum of 30 independent runs was conducted for each algorithm.
- Random seeds were recorded.
- Best and average route distances were calculated.
- Standard deviation was used to measure variation between runs.
- Execution time was recorded to evaluate computational efficiency.

## Scalability Testing

Both algorithms were tested using five different problem sizes:
- 10 cities
- 20 cities
- 30 cities
- 40 cities
- 50 cities

Performance was evaluated in terms of:
- Average route distance.
- Execution time.
- Convergence behaviour.
- Variation across independent runs.
- Scalability.

### Matched Evaluation Iterations

Additional experiments were conducted using approximately equivalent numbers of route evaluations for both algorithms.

This provided a further comparison of solution quality and execution time under a more comparable computational budget.

## Results and Visualisations

The `Results/` directory contains the experimental data and generated visualisations.

These include:
- Algorithm convergence graphs.
- Parameter tuning comparisons.
- Best and average route distance comparisons.
- Execution time comparisons.
- Scalability graphs.
- Statistical analysis results.
- CSV files containing the best routes found.

## Documentation

Further project documentation can be found in the `Documentation/` directory.

- `Coursework Technical Report` My report for the coursework.
- `AI_Usage_Declaration.md` describes how generative AI tools were used during development.

## Author

**Name:** Will Keogh

**University:** University of the West of England 

**Module:** AI for Search and Optimisation

**Academic Year:** 2026

**GitHub Repository:** https://github.com/WillKeogh3/AISO-Coursework
