"""Practical 27: Predict examination outcome from attendance and internal marks."""

def predict_performance(attendance_percent, internal_marks):
    if not 0 <= attendance_percent <= 100:
        raise ValueError("Attendance must be between 0 and 100.")
    if not 0 <= internal_marks <= 40:
        raise ValueError("Internal marks must be between 0 and 40.")
    if attendance_percent >= 75 and internal_marks >= 24:
        return "Likely to perform well"
    if attendance_percent >= 60 and internal_marks >= 16:
        return "Moderate performance; improvement recommended"
    return "At risk; additional preparation recommended"

if __name__ == "__main__":
    attendance = float(input("Attendance percentage: "))
    internal = float(input("Internal assessment marks (out of 40): "))
    print("Prediction:", predict_performance(attendance, internal))
    print("This is a simple rule-based demonstration, not a trained predictive model.")
