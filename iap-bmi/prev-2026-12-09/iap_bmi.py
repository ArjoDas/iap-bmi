"""
IAP 2015 BMI classification for Indian children aged 5-18 years.

Cut-offs come from Khadilkar et al., "Revised IAP growth charts for height,
weight and body mass index for 5- to 18-year-old Indian children",
Indian Pediatrics 2015;52:47-55 (Table VI boys, Table VII girls).

  BMI >= 27 adult-equivalent line (top red)     -> Obese
  BMI >= 23 adult-equivalent line (2nd red)     -> Overweight
  BMI >= 3rd percentile line (bottom black)     -> Normal
  BMI <  3rd percentile line                    -> Underweight

The tables are given every 0.5 years; ages in between are linearly
interpolated, which is the same as reading between grid lines on the chart.
"""

from bisect import bisect_right
from datetime import date

AGES = [5.0 + 0.5 * i for i in range(27)]  # 5.0, 5.5, ... 18.0

# Each list has one value per age in AGES.
CUTOFFS = {
    "F": {
        "p3":   [11.9, 11.9, 12.0, 12.1, 12.1, 12.2, 12.3, 12.3, 12.4, 12.5,
                 12.7, 12.8, 13.0, 13.2, 13.4, 13.7, 13.9, 14.1, 14.3, 14.5,
                 14.7, 14.9, 15.0, 15.2, 15.4, 15.5, 15.7],
        "ae23": [15.5, 15.7, 15.9, 16.1, 16.4, 16.6, 16.9, 17.2, 17.6, 18.0,
                 18.4, 18.8, 19.3, 19.8, 20.2, 20.7, 21.1, 21.5, 21.8, 22.0,
                 22.3, 22.4, 22.6, 22.8, 22.9, 23.1, 23.2],
        "ae27": [18.0, 18.3, 18.6, 18.9, 19.3, 19.7, 20.1, 20.5, 21.0, 21.4,
                 21.9, 22.5, 23.0, 23.6, 24.1, 24.7, 25.2, 25.6, 25.9, 26.2,
                 26.3, 26.4, 26.5, 26.6, 26.7, 26.7, 26.8],
    },
    "M": {
        "p3":   [12.1, 12.2, 12.2, 12.3, 12.3, 12.4, 12.5, 12.6, 12.7, 12.8,
                 12.9, 13.0, 13.1, 13.2, 13.3, 13.5, 13.6, 13.7, 13.8, 14.0,
                 14.2, 14.4, 14.6, 14.9, 15.1, 15.4, 15.6],
        "ae23": [15.7, 15.8, 16.0, 16.1, 16.3, 16.5, 16.7, 17.0, 17.3, 17.6,
                 18.0, 18.3, 18.7, 19.1, 19.5, 19.8, 20.2, 20.5, 20.8, 21.1,
                 21.4, 21.7, 22.0, 22.4, 22.6, 22.9, 23.2],
        "ae27": [17.5, 17.6, 17.8, 18.0, 18.2, 18.5, 18.8, 19.2, 19.6, 20.1,
                 20.5, 21.0, 21.5, 22.1, 22.6, 23.0, 23.4, 23.8, 24.2, 24.5,
                 24.9, 25.2, 25.5, 25.8, 26.0, 26.3, 26.6],
    },
}

_GENDER_ALIASES = {
    "m": "M", "male": "M", "boy": "M", "b": "M",
    "f": "F", "female": "F", "girl": "F", "g": "F",
}


def _normalise_gender(gender):
    key = str(gender).strip().lower()
    if key not in _GENDER_ALIASES:
        raise ValueError(f"Unrecognised gender {gender!r}; use 'M'/'F' (or male/female, boy/girl).")
    return _GENDER_ALIASES[key]


def _interpolate(age, values):
    """Linear interpolation of a cut-off line at the given age."""
    if age <= AGES[0]:
        return values[0]
    if age >= AGES[-1]:
        return values[-1]
    i = bisect_right(AGES, age) - 1
    a0, a1 = AGES[i], AGES[i + 1]
    v0, v1 = values[i], values[i + 1]
    return v0 + (v1 - v0) * (age - a0) / (a1 - a0)


def cutoffs_for(age, gender):
    """Return the three cut-off BMIs for this age and gender (handy for showing on a report)."""
    g = _normalise_gender(gender)
    if not (5.0 <= age <= 18.0):
        raise ValueError(f"Age {age} is outside the 5-18 year range of the IAP 2015 charts.")
    return {name: round(_interpolate(age, line), 2) for name, line in CUTOFFS[g].items()}


def classify_bmi(bmi, gender, age):
    """
    bmi    : BMI in kg/m^2
    gender : 'M' or 'F' (also accepts male/female, boy/girl)
    age    : age in years as a decimal, e.g. 9.75 (must be 5-18)

    Returns one of: 'Obese', 'Overweight', 'Normal', 'Underweight'
    """
    c = cutoffs_for(age, gender)
    if bmi >= c["ae27"]:
        return "Obese"
    if bmi >= c["ae23"]:
        return "Overweight"
    if bmi >= c["p3"]:
        return "Normal"
    return "Underweight"


# ---- Optional helpers -------------------------------------------------------

def bmi_from(weight_kg, height_cm):
    """BMI = weight (kg) / height (m)^2"""
    h = height_cm / 100
    return weight_kg / (h * h)


def age_in_years(dob, on=None):
    """Decimal age from date of birth, e.g. age_in_years(date(2015, 3, 20))."""
    on = on or date.today()
    return (on - dob).days / 365.25


if __name__ == "__main__":
    examples = [
        (14.0, "F", 8.0),   # normal girl
        (25.0, "F", 12.0),  # obese girl
        (21.0, "M", 12.0),  # overweight boy
        (13.0, "M", 15.0),  # underweight boy
    ]
    for bmi, g, age in examples:
        print(f"BMI {bmi:>5} | {g} | age {age:>4} -> {classify_bmi(bmi, g, age)}  {cutoffs_for(age, g)}")
