from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))

CP_WEIGHT = {"Typical Angina": 30, "Atypical Angina": 15, "Non-Anginal": 5, "Asymptomatic": 20}

def predict_heart_disease(age: float, sex: str, chest_pain: str, resting_bp: float, cholesterol: float, max_hr: float):
    score = 0.0
    score += (age / 60.0) * 20.0
    score += 10.0 if sex.title() == "Male" else 5.0
    score += CP_WEIGHT.get(chest_pain.title(), 10)
    score += (resting_bp / 140.0) * 15.0
    score += (cholesterol / 220.0) * 20.0
    score -= (max_hr / 160.0) * 10.0 # higher reserve heart rate is protective

    risk_pct = max(5.0, min(95.0, round(score, 1)))

    if risk_pct >= 65.0:
        tier = "Severe Cardiac Risk"
        badge = "badge-danger"
        action = "Immediate cardiology consultation, 12-lead ECG and echocardiogram required."
    elif risk_pct >= 40.0:
        tier = "Moderate Risk"
        badge = "badge-warning"
        action = "Lipid profile optimization, treadmill stress test (TMT) recommended."
    else:
        tier = "Low Cardiac Risk"
        badge = "badge-success"
        action = "Normal cardiac profile. Maintain cardiovascular fitness."

    return {
        "cardiac_risk_pct": risk_pct,
        "risk_tier": tier,
        "badge": badge,
        "clinical_action": action
    }

def main():
    print("=== Cardiac Risk Assessment CLI ===")
    age = float(input("Patient Age (e.g. 58): ") or 58)
    sex = input("Sex (Male / Female): ") or "Male"
    cp = input("Chest Pain Type (Typical Angina / Atypical Angina / Non-Anginal): ") or "Typical Angina"
    bp = float(input("Resting BP in mmHg (e.g. 142): ") or 142)
    chol = float(input("Serum Cholesterol in mg/dL (e.g. 245): ") or 245)
    hr = float(input("Max Heart Rate (e.g. 148): ") or 148)

    res = predict_heart_disease(age, sex, cp, bp, chol, hr)
    print(f"\nCardiac Risk: {res['cardiac_risk_pct']}% ({res['risk_tier']})")
    print(f"Clinical Action: {res['clinical_action']}")

if __name__ == "__main__":
    main()
