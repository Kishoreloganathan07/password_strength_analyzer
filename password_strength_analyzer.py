import re
import os
from datetime import datetime

os.makedirs("reports", exist_ok=True)

def analyze_password(password):
    score = 0
    suggestions = []

    # Length Check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Number Check
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    # Determine Strength
    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return strength, score, suggestions


while True:
    password = input("\nEnter Password (or type exit): ")

    if password.lower() == "exit":
        break

    strength, score, suggestions = analyze_password(password)

    print("\n===== PASSWORD ANALYSIS =====")
    print("Strength:", strength)
    print("Score:", score, "/ 6")

    if suggestions:
        print("\nSuggestions:")
        for s in suggestions:
            print("-", s)
    else:
        print("\nExcellent password!")

    # Save Report
    report_path = "reports/password_report.txt"

    with open(report_path, "w") as report:
        report.write("PASSWORD STRENGTH ANALYZER REPORT\n")
        report.write("=" * 50 + "\n")
        report.write(f"Generated: {datetime.now()}\n\n")
        report.write(f"Password: {password}\n")
        report.write(f"Strength: {strength}\n")
        report.write(f"Score: {score}/6\n\n")

        if suggestions:
            report.write("Suggestions:\n")
            for s in suggestions:
                report.write(f"- {s}\n")

    print(f"\nReport saved to: {report_path}")