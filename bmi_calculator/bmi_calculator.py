"""BMI calculation with WHO categories."""
import argparse


def bmi(weight_kg, height_m):
    if height_m <= 0 or weight_kg <= 0:
        raise ValueError("weight and height must be positive")
    return weight_kg / (height_m ** 2)


def category(value):
    if value < 18.5:
        return "Underweight"
    if value < 25:
        return "Normal"
    if value < 30:
        return "Overweight"
    return "Obese"


def healthy_weight_range(height_m):
    return 18.5 * height_m ** 2, 24.9 * height_m ** 2


def main():
    p = argparse.ArgumentParser(description="Calculate BMI")
    p.add_argument("--weight", type=float, required=True, help="kilograms")
    p.add_argument("--height", type=float, required=True, help="meters")
    a = p.parse_args()
    value = bmi(a.weight, a.height)
    lo, hi = healthy_weight_range(a.height)
    print(f"BMI: {value:.1f} ({category(value)})")
    print(f"Healthy weight range: {lo:.1f} - {hi:.1f} kg")


if __name__ == "__main__":
    main()
