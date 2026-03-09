from fastapi import APIRouter, UploadFile, File
from services.data_service import process_file
import pandas as pd
router = APIRouter()

# @router.post("/upload")

# async def process_file(file: UploadFile):

#     df = pd.read_csv(file.file)

#     return {
#         "columns": df.columns.tolist(),
#         "sample": df.head(10).to_dict(orient="records"),
#         "summary": df.describe().to_dict()
#     }

@router.post("/upload")
async def process_file(file: UploadFile):

    global dataset
    filename = file.filename

    if filename.endswith(".csv"):
        dataset = pd.read_csv(file.file)

    elif filename.endswith(".xlsx"):
        dataset = pd.read_excel(file.file)

    elif filename.endswith(".txt"):
        content = (await file.read()).decode()
        dataset = pd.DataFrame({"text": content.split("\n")})

    else:
        return {"error": "Unsupported file type"}

    return {
        "columns": dataset.columns.tolist(),
        "sample": dataset.head(10).to_dict(orient="records")
    }