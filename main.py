from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import uvicorn
from calculators.fluid import calculate_fluid_requirements
from calculators.bmi import calculate_bmi
from calculators.dosage import calculate_dosage

app = FastAPI(title="Clinical Calculators API")

# ------------------ Calculator Models ------------------
class FluidRequirementsInput(BaseModel):
    age: float
    weight: float

class BMIInput(BaseModel):
    weight: float  # kg
    height: float  # meters

class DosageInput(BaseModel):
    weight: float  # kg
    dosage_per_kg: float  # mg/kg

# ------------------ API Endpoints ------------------
@app.post("/calculate/fluid-requirements")
async def fluid_requirements_endpoint(input: FluidRequirementsInput):
    try:
        return calculate_fluid_requirements(input.age, input.weight)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/calculate/bmi")
async def bmi_endpoint(input: BMIInput):
    try:
        return calculate_bmi(input.weight, input.height)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/calculate/dosage")
async def dosage_endpoint(input: DosageInput):
    try:
        return calculate_dosage(input.weight, input.dosage_per_kg)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Clinical Calculators API", "version": "1.0"}

# ------------------ Run Application ------------------
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-wordpress-site.com"],  # Your WordPress domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
