"""Practical 18: Simple car fault diagnosis using IF-THEN rules."""

RULES = [
    ({"engine_will_not_crank", "lights_dim"}, "Weak or discharged battery"),
    ({"engine_will_not_crank", "lights_bright"}, "Starter motor or starter circuit problem"),
    ({"engine_cranks", "engine_does_not_start", "fuel_low"}, "Insufficient fuel"),
    ({"engine_cranks", "engine_does_not_start", "fuel_ok"}, "Ignition or fuel-delivery system problem"),
    ({"engine_overheats", "coolant_low"}, "Low coolant or cooling-system leak"),
    ({"brake_warning_light", "brake_fluid_low"}, "Low brake fluid; vehicle should not be driven until checked"),
]

def diagnose(symptoms):
    symptoms = set(symptoms)
    return [diagnosis for conditions, diagnosis in RULES if conditions <= symptoms]

if __name__ == "__main__":
    print("Enter symptoms separated by commas.")
    print("Examples: engine_will_not_crank,lights_dim")
    entered = input("Symptoms: ").strip()
    symptoms = {s.strip().lower() for s in entered.split(",") if s.strip()}
    matches = diagnose(symptoms)
    print("\nPossible diagnosis:")
    if matches:
        for item in matches:
            print("-", item)
    else:
        print("No rule matched. Further inspection is required.")
    print("This educational example is not a substitute for professional vehicle inspection.")
