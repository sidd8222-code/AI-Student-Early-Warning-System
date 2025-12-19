def calculate_risk(attendance, marks, assignments):
    risk = 0

    if attendance < 60:
        risk += 40
    if marks < 50:
        risk += 40
    if assignments < 60:
        risk += 20

    return risk
