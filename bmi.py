def calculate_bmi(weight: float, height: float) -> dict:
    """Calculate BMI and category"""
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be positive")
    
    bmi = weight / (height ** 2)
    bmi_rounded = round(bmi, 1)
    
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 25:
        category = "Normal"
    elif 25 <= bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    
    return {
        "bmi": bmi_rounded,
        "category": category
    }