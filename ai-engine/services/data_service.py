import pandas as pd

async def process_file(file):
    try:
        df = pd.read_csv(file.file, encoding='utf-8')
    except UnicodeDecodeError:
        file.file.seek(0)  # 🔥 reset pointer
        df = pd.read_csv(file.file, encoding='latin-1')

    return {
        "columns": df.columns.tolist(),
        "data": df.head(50).to_dict(orient="records")  # limit rows 🔥
    }