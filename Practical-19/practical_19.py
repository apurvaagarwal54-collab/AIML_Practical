"""Practical 19: Conditional and posterior probability using Bayes' theorem."""

def conditional_probability(joint, evidence):
    if evidence == 0:
        raise ValueError("Evidence probability must be non-zero.")
    return joint / evidence

def bayes(prior_disease, sensitivity, false_positive_rate):
    # P(D|+) = P(+|D)P(D) / P(+)
    p_positive = sensitivity * prior_disease + false_positive_rate * (1 - prior_disease)
    posterior = sensitivity * prior_disease / p_positive
    return p_positive, posterior

if __name__ == "__main__":
    prior = 0.01
    sensitivity = 0.95
    false_positive = 0.05
    p_test_positive, p_disease_given_positive = bayes(prior, sensitivity, false_positive)
    print(f"P(positive test) = {p_test_positive:.4f}")
    print(f"P(disease | positive test) = {p_disease_given_positive:.4f}")
    print(f"Posterior percentage = {p_disease_given_positive * 100:.2f}%")
