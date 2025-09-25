def calculate_fluid_requirements(age: float, weight: float) -> dict:
    """Calculate daily fluid requirements using Holliday-Segar method"""
    if age < 0 or weight <= 0:
        raise ValueError("Age must be ≥0 and weight must be >0")
    
    if age < 18:
        if weight <= 10:
            fluid = 100 * weight
        elif weight <= 20:
            fluid = 1000 + 50 * (weight - 10)
        else:
            fluid = 1000 + 500 + 20 * (weight - 20)
        method = "Holliday-Segar method"
    else:
        fluid = 30 * weight
        method = "Adult formula (30 mL/kg/day)"
    
    return {
        "method": method,
        "daily_fluid_ml": round(fluid),
        "daily_fluid_liters": round(fluid / 1000, 1)
    }