"""Practical 20: Exact inference in a small Burglary-Alarm Bayesian Network."""

# Network: B -> A <- E, A -> J, A -> M
P_B = 0.001
P_E = 0.002
P_A = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001,
}
P_J_TRUE_GIVEN_A = {True: 0.90, False: 0.05}
P_M_TRUE_GIVEN_A = {True: 0.70, False: 0.01}

def bernoulli(value, p_true):
    return p_true if value else 1 - p_true

def joint_probability(b, e, a, j, m):
    p = bernoulli(b, P_B) * bernoulli(e, P_E)
    p *= bernoulli(a, P_A[(b, e)])
    p *= bernoulli(j, P_J_TRUE_GIVEN_A[a])
    p *= bernoulli(m, P_M_TRUE_GIVEN_A[a])
    return p

def posterior_burglary_given_calls():
    numerator = denominator = 0.0
    for b in (False, True):
        for e in (False, True):
            for a in (False, True):
                p = joint_probability(b, e, a, True, True)
                denominator += p
                if b:
                    numerator += p
    return numerator / denominator

if __name__ == "__main__":
    print("P(Burglary | JohnCalls=True, MaryCalls=True) =",
          round(posterior_burglary_given_calls(), 6))
