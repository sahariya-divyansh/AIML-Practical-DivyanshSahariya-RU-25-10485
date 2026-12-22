# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 3 - Knowledge Representation and Reasoning
# Practical : 17 - Legal Eligibility Checker

# Simplified rules based on Indian law, for study purpose only:
#   Voting     : Indian citizen, 18 or above, name in the electoral roll
#   Driving    : 16+ for a gearless two-wheeler up to 50cc, 18+ for car or geared bike,
#                and a valid licence
#   Employment : below 14 not allowed, 14 to 17 only non-hazardous work, 18+ any work


def check_voting(p):
    reasons = []
    if not p["citizen"]:
        reasons.append("must be an Indian citizen")
    if p["age"] < 18:
        reasons.append(f"must be 18 or above (age is {p['age']})")
    if not p["registered_voter"]:
        reasons.append("name must be in the electoral roll")
    return not reasons, reasons


def check_driving(p):
    vehicle = p["vehicle"]
    minimum = 16 if vehicle == "gearless 50cc" else 18
    reasons = []
    if p["age"] < minimum:
        reasons.append(f"must be {minimum} or above for {vehicle} (age is {p['age']})")
    if not p["licence"]:
        reasons.append("must have a valid driving licence")
    return not reasons, reasons


def check_employment(p):
    if p["age"] < 14:
        return False, ["child below 14 cannot be employed"]
    if p["age"] < 18 and p["hazardous_job"]:
        return False, ["person of 14 to 17 cannot do hazardous work"]
    return True, []


RULES = {"Voting": check_voting, "Driving": check_driving, "Employment": check_employment}


def main():
    people = [
        {"name": "Aarav", "age": 20, "citizen": True, "registered_voter": True,
         "licence": True, "vehicle": "car", "hazardous_job": False},
        {"name": "Sneha", "age": 17, "citizen": True, "registered_voter": False,
         "licence": True, "vehicle": "gearless 50cc", "hazardous_job": True},
        {"name": "John", "age": 35, "citizen": False, "registered_voter": False,
         "licence": False, "vehicle": "car", "hazardous_job": True},
        {"name": "Kabir", "age": 12, "citizen": True, "registered_voter": False,
         "licence": False, "vehicle": "gearless 50cc", "hazardous_job": False},
        {"name": "Meera", "age": 18, "citizen": True, "registered_voter": True,
         "licence": True, "vehicle": "geared bike", "hazardous_job": True},
    ]
    print("LEGAL ELIGIBILITY CHECKER")
    for person in people:
        print(f"\n{person['name']}, age {person['age']}")
        for area, rule in RULES.items():
            eligible, reasons = rule(person)
            print(f"  {area:<11}: {'ELIGIBLE' if eligible else 'NOT ELIGIBLE'}")
            for reason in reasons:
                print(f"               - {reason}")


if __name__ == "__main__":
    main()
