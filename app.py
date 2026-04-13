from fastapi import FastAPI, HTTPException
import pandas as pd
import pickle
from pydantic import BaseModel, Field
import logging
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO)

# 🔹 Load model + columns
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

class InputData(BaseModel):
    area: float = Field(..., gt=0)
    bhk: int = Field(..., gt=0)
    region: str

@app.get("/")
def home():
    return {"message": "House Price API Running"}

@app.get("/health")
def health():
    return {"status": "running"}

@app.post("/predict")
def predict(data: InputData):
    try:
        # 🔹 Normalize region input
        region_input = data.region.strip()

        # 🔹 Initialize input
        input_dict = {col: 0 for col in columns}

        input_dict['area'] = data.area
        input_dict['bhk'] = data.bhk

        # 🔹 Handle region
        region_col = f"region_{region_input}"

        if region_col in input_dict:
            input_dict[region_col] = 1
        else:
            # fallback to 'other'
            if "region_other" in input_dict:
                input_dict["region_other"] = 1
            else:
                raise HTTPException(
                    status_code=400,
                    detail=f"Unknown region: {data.region}"
                )

        # 🔹 Create DataFrame
        input_df = pd.DataFrame([input_dict])[columns]

        prediction = model.predict(input_df)

        return {
            "input": data.dict(),
            "predicted_price_lakhs": float(prediction[0]),
            "status": "success"
        }

    except Exception as e:
        logging.error(str(e))
        raise HTTPException(status_code=500, detail=str(e))