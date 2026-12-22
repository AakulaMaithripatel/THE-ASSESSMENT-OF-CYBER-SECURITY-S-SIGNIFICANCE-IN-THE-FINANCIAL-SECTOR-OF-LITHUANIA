def calculate_risk(likelihood, impact):
    """
    Simple baseline risk scoring.
    Likelihood and impact must each be from 1 (low) to 5 (very high).
    Score = likelihood x impact, giving a range from 1 to 25.
    """
    if likelihood < 1 or likelihood > 5 or impact < 1 or impact > 5:
        raise ValueError("Likelihood and impact must be between 1 and 5.")

    score = likelihood * impact

    if score >= 15:
        level = "High"
    elif score >= 8:
        level = "Medium"
    else:
        level = "Low"

    return score, level
