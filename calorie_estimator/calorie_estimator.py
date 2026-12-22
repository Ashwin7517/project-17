"""Estimate BMR and daily calorie targets (Mifflin-St Jeor)."""
import argparse

ACTIVITY = {"sedentary": 1.2, "light": 1.375, "moderate": 1.55, "active": 1.725}


def bmr(weight_kg, height_cm, age, sex="male"):
    if min(weight_kg, height_cm, age) <= 0:
        raise ValueError("inputs must be positive")
    offset = 5 if sex.lower().startswith("m") else -161
    return 10 * weight_kg + 6.25 * height_cm - 5 * age + offset


def target(weight_kg, height_cm, age, sex="male", activity="moderate", goal="maintain"):
    if activity not in ACTIVITY:
        raise ValueError(f"unknown activity: {activity}")
    tdee = bmr(weight_kg, height_cm, age, sex) * ACTIVITY[activity]
    adjustment = {"cut": -500, "maintain": 0, "bulk": 300}.get(goal, 0)
    return tdee + adjustment


def main():
    p = argparse.ArgumentParser(description="Estimate daily calorie target")
    p.add_argument("--weight", type=float, required=True, help="kg")
    p.add_argument("--height", type=float, required=True, help="cm")
    p.add_argument("--age", type=int, required=True)
    p.add_argument("--sex", choices=["male", "female"], default="male")
    p.add_argument("--activity", choices=list(ACTIVITY), default="moderate")
    p.add_argument("--goal", choices=["cut", "maintain", "bulk"], default="maintain")
    a = p.parse_args()
    b = bmr(a.weight, a.height, a.age, a.sex)
    print(f"BMR: {b:.0f} kcal/day")
    print(f"Target ({a.goal}): {target(a.weight, a.height, a.age, a.sex, a.activity, a.goal):.0f} kcal/day")


if __name__ == "__main__":
    main()
