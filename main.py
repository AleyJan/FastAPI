from fastapi import FastAPI, Path, HTTPException
import json

app = FastAPI()

def load_data():
    with open("patients.json","r") as f:
        data = json.load(f)

    return data    

@app.get("/")
def home():
    return {"message":"Patient Management System"}

@app.get("/viewAllPatients")
def viewAllPatients():
    data = load_data()
    return data

@app.get("/viewPatientByID/{patient_id}")
def viewPatientData(patient_id: str = Path(description="ID of the patient in DB", example="P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")

    
@app.get("/viewpatientByName/{name}")
def viewPatient(name: str):
    data = load_data()
    print("loaded data",data)
    for patient_id, patient_info in data.items(): #  .items gives us key value pair of single entry of a patient, means single patient id in key and its info in value
        # print("dataItems",data.items())
        if patient_info.get("name", "").lower() == name.lower():
            return patient_info
    raise HTTPException(status_code=404, detail="Patient not found")

