import random

def gale_shapley(n):
    """
    Perform the Gale-Shapley algorithm to find a stable matching for a population of size n
    """

    # Generate random preferences for men and women
    # Note that the following data structure should be interpreted in different ways:
    M_preferences = [random.sample(range(n), n) for _ in range(n)] # Mpreferences[man][rank] = woman
    W_ranks = [random.sample(range(n), n) for _ in range(n)] # Wpreferences[woman][man] = rank

    # Index-value transpose on each sub-array
    M_ranks = [[-1 for _ in range(n)] for __ in range(n)]
    for i in range(n):
        for j in range(n):
            M_ranks[i][M_preferences[i][j]] = j

    # Initially, all women are unmatched
    deferred_acceptance = [-1] * n # deferred_acceptance[woman] = man | -1

    # Track which women each man has proposed to
    proposals = [[False] * n for _ in range(n)]

    # Track iterations for visualisation
    iteration = 0 

    # While not all women have been proposed to
    while -1 in deferred_acceptance: 

        print(f"Iteration {iteration}:")
        print(f"Unproposed to women: {deferred_acceptance.count(-1)}")
        print(f"Current engagements: {[(f'M{m+1}', f'W{w+1}') for m, w in enumerate(deferred_acceptance) if w != -1]}\n")

        for man in range(n):
            if man in deferred_acceptance: # man currently has a match so probably shouldn't be proposing to anyone
                continue
            
            # identify which woman is the man's next top choice
            for woman in M_preferences[man]:
                if not proposals[man][woman]: # check if the man has already proposed to the woman
                    proposals[man][woman] = True
                    break
            
            # 'woman' is now the man's top choice (of those he has not yet proposed to)
            if deferred_acceptance[woman] == -1:
                deferred_acceptance[woman] = man
                
            elif W_ranks[man] > W_ranks[deferred_acceptance[woman]]: # new man is better than her current match
                deferred_acceptance[woman] = man

        iteration += 1

    engagements = [[m, w] for m, w in enumerate(deferred_acceptance)]
    return engagements, M_ranks, W_ranks


# main

n = 3  # Number of men and women
stable_matching, M_ranks, W_ranks = gale_shapley(n)
print(f"Final engagements: {[(f'M{_[0]}', f'W{_[1]}') for _ in stable_matching] }\n")

# Thanks ChatGPT for formatting the print output!
# Doesn't work too well for n>10
print("\nMen's ranks of women")
print("  " + " ".join([f"W{i}" for i in range(n)]))
for i, row in enumerate(M_ranks):
    print(f"M{i} " + "  ".join(map(str, row)))

print("\nWomen's ranks of men")
print("  " + " ".join([f"M{i}" for i in range(n)]))
for i, row in enumerate(W_ranks):
    print(f"W{i} " + "  ".join(map(str, row)))