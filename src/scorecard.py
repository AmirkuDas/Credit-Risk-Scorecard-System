def generate_credit_score(pd):

    score = int(
        850 -
        (pd * 550)
    )

    if score < 300:
        score = 300

    if score > 850:
        score = 850

    return score


def risk_band(pd):

    if pd < 0.10:
        return "Low Risk"

    elif pd < 0.25:
        return "Medium Risk"

    else:
        return "High Risk"


def loan_decision(pd):

    if pd < 0.25:
        return "Approved"

    return "Rejected"