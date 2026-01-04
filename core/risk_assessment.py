
HIGH_RISK_KEYWORDS = ["eval(", "exec(", "os.system", "subprocess"]

def assess_risk(file: str, new_code: str) -> dict:
    risk = "low"
    reasons = []

    for kw in HIGH_RISK_KEYWORDS:
        if kw in new_code:
            risk = "high"
            reasons.append(f"Опасная конструкция: {kw}")

    if len(new_code.splitlines()) > 300:
        risk = "medium"
        reasons.append("Большое изменение")

    return {"level": risk, "reasons": reasons}
