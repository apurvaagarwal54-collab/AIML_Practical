"""Practical 21: Combine certainty factors for rule-based outcomes."""

def combine_cf(cf1, cf2):
    """MYCIN-style combination for two positive or two negative CFs."""
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    if cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))

def infer_diagnosis(evidence):
    # Each evidence item contributes a certainty factor to the hypothesis.
    cf = 0.0
    for value in evidence:
        cf = combine_cf(cf, value)
    return cf

if __name__ == "__main__":
    evidence_cf = [0.6, 0.5, -0.2]
    result = infer_diagnosis(evidence_cf)
    print("Evidence confidence factors:", evidence_cf)
    print(f"Combined confidence factor: {result:.3f}")
    print("Interpretation:", "supports hypothesis" if result > 0 else "does not support hypothesis")
