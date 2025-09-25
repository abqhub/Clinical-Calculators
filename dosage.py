def calculate_dosage(weight: float, dosage_per_kg: float) -> dict:
    """Calculate medication dosage"""
    if weight <= 0 or dosage_per_kg <= 0:
        raise ValueError("Weight and dosage must be positive")
    
    total_dosage = weight * dosage_per_kg
    return {
        "total_dosage_mg": round(total_dosage, 2),
        "dosage_per_kg": dosage_per_kg
    }