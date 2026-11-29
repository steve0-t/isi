# Local search for the N-Queens problem.
#
# Everything about the problem itself is already implemented in core/state.py.
# Only use these helpers - you do not need to know how the conflicts are counted:
#
#   state.conflicts()        -> int, heuristic h (pairs of attacking queens), we MINIMIZE it
#   state.is_goal()          -> True when conflicts() == 0
#   state.best_neighbor()    -> the neighbour with the lowest h (ties broken randomly)
#   state.random_neighbor()  -> one random neighbour (one queen moved within its column)
#   NQueensState.random(n)   -> a new random board of size n
#
#   Genetic algorithm (a board = one individual / chromosome):
#   parent1.crossover(parent2)          -> child: first part of parent1 + rest of parent2
#   child.mutate()                      -> child with one queen moved randomly
#   tournament_selection(population)    -> a good (not always the best) individual
#
# Every function returns a pair:  (final_state, history)
#   history = list of states, history[0] = start_state.
#   Append the current state to history ONCE PER ITERATION. The GUI replays it
#   and draws the plot of h (and T) over time.
#   (Genetic algorithm: one iteration = one generation, append the best individual.)
#
# TODO:                                    GUI button
#   1. hill_climbing                  ->  [Hill Climbing]
#   2. simulated_annealing            ->  [Simulated Annealing]
#   3. random_restart_hill_climbing   ->  [Random-restart HC]   (bonus)
#   4. genetic_algorithm              ->  [Genetic Algorithm]
#
# Until a function is implemented, its button shows "Not implemented".

import math
import random

from .state import NQueensState, tournament_selection


# =====================================================================
# TODO 1: HILL CLIMBING                       GUI button: [Hill Climbing]
# ---------------------------------------------------------------------
# Steepest descent: always move to the BEST neighbour. Stop when no neighbour
# is better -> the result is often a LOCAL MINIMUM (h > 0, red queens remain).
# Inputs: start_state = the board in the GUI, max_steps = slider "Max steps"
# =====================================================================
def hill_climbing(start_state, max_steps=1000):
    current = start_state
    history = [current]

    for _ in range(0, max_steps):
        if current.is_goal():
            break
        best_neigh = current.best_neighbor()
        if best_neigh.conflicts() >= current.conflicts():
            break
        current = best_neigh
        history.append(best_neigh)
    return current, history


# =====================================================================
# TODO 2: SIMULATED ANNEALING                 GUI button: [Simulated Annealing]
# ---------------------------------------------------------------------
# Take a RANDOM neighbour. A better one is always accepted, a worse one only with
# probability exp(-delta / T). The temperature T slowly decreases, so at the start
# the search can escape local minima and at the end it behaves like hill climbing.
# Inputs: t_start = slider "Initial temperature T0", cooling = slider "Cooling rate",
#         max_steps = slider "Max steps"
# =====================================================================
def simulated_annealing(
    start_state, t_start=2.0, cooling=0.995, t_min=0.001, max_steps=20_000
):
    current = start_state
    history = [current]
    T = t_start

    for _ in range(0, max_steps):
        if current.is_goal() or T < t_min:
            break
        # best_neigh = current.best_neighbor()
        rand_neigh = current.random_neighbor()
        delta = rand_neigh.conflicts() - current.conflicts()
        if delta < 0:
            current = rand_neigh
        elif random.random() < math.exp(-delta / T):
            current = rand_neigh
        history.append(current)
    return current, history


# =====================================================================
# TODO 3 (bonus): RANDOM-RESTART HILL CLIMBING     GUI button: [Random-restart HC]
# ---------------------------------------------------------------------
# Hill climbing got stuck? Start it again from a new random board.
# Repeat until a solution is found (or max_restarts is used up).
# Inputs: start_state = the board in the GUI, max_restarts = 50 (fixed)
# =====================================================================
def random_restart_hill_climbing(start_state, max_restarts=50):
    final_state, history = hill_climbing(start_state=start_state)

    for _ in range(0, max_restarts):
        if final_state.is_goal():
            return final_state, history

        new_board: NQueensState = NQueensState.random(start_state.n)
        final_state, h = hill_climbing(start_state=new_board)
        history.extend(h)
    return (final_state, history)


# =====================================================================
# TODO 4: GENETIC ALGORITHM                   GUI button: [Genetic Algorithm]
# ---------------------------------------------------------------------
# Evolve a POPULATION of boards: the best ones survive (elitism), parents are
# chosen by tournament selection, children are made by crossover and mutation.
# One iteration = one generation.
# Inputs: population_size = slider "Population size", generations = slider
#         "Max generations", mutation_rate = slider "Mutation rate", elite = 2 (fixed)
# =====================================================================
def genetic_algorithm(
    start_state: NQueensState,
    population_size=100,
    generations=1000,
    mutation_rate=0.5,
    elite=2,
):
    population = [start_state]
    for i in range(1, population_size):
        population.append(NQueensState.random(n=start_state.n))

    history: list[NQueensState] = []

    for _ in range(0, generations):
        population.sort(key=(lambda conf: conf.conflicts()))
        best = population[0]
        history.append(best)
        if best.is_goal():
            break

        new_population = population[:elite]
        while len(new_population) < population_size:
            parent1 = tournament_selection(population=population)
            parent2 = tournament_selection(population=population)
            child = parent1.crossover(parent2)

            if random.random() < mutation_rate:
                child = child.mutate()

            new_population.append(child)

        population = new_population
    return population[0], history
