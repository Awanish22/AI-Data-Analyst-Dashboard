from openai import OpenAI
# client = OpenAI(api_key="YOUR_API_KEY")

# def generate_response(query):
#     prompt = f"""
#     Dataset:
#     {query.data}

#     Question:
#     {query.message}
#     """

#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[{"role": "user", "content": prompt}],
#     )

#     return {"reply": response.choices[0].message.content}
from groq import Groq
import pandas as pd
client = Groq(api_key=Groq_API_KEY)

# def generate_response(query):
#     prompt = f"""
# You are a business data analyst AI.

# Dataset:
# {query.data}

# User Question:
# {query.message}

# Rules:
# - Answer the question directly using the dataset
# - Do NOT invent data
# - Use only the dataset values
# - If the user asks for a specific value (highest, lowest, average), return the exact result
# - Keep answer short and clear

# Example:
# Question: highest salary
# Answer: John has the highest salary with $9000.

# If analysis is needed, give 2–3 short insights only.
# """

#     response = client.chat.completions.create(
#         model="llama-3.1-8b-instant",
#         messages=[{"role": "user", "content": prompt}],
#     )

#     return {
#         "reply": response.choices[0].message.content.strip()
#     }



# def generate_response(query):

#     data = query.data

#     print("DATA RECEIVED:", data)

#     # FIX HERE
#     df = pd.DataFrame(data["sample"])

#     message = query.message.lower()

#     # Example chart logic
#     if "mpg" in message:

#         return {
#             "type": "chart",
#             "chart": "bar",
#             "labels": df["model"].tolist(),
#             "values": df["mpg"].tolist(),
#             "y": "mpg"
#         }

#     return {
#         "reply": "Ask about mpg, hp, wt etc to generate charts"
#     }

def generate_response(query):

    data = query.data

    print("DATA RECEIVED:", data)

    df = pd.DataFrame(data["sample"])

    message = query.message.lower()

    columns = df.columns.tolist()

    # detect column mentioned in question
    for col in columns:

        if col.lower() in message:

            return {
                "type": "chart",
                "chart": "bar",
                "labels": df.index.astype(str).tolist(),
                "values": df[col].tolist(),
                "y": col
            }

    # If user asks highest / max
    if "highest" in message or "max" in message:

        numeric_cols = df.select_dtypes(include="number").columns

        if len(numeric_cols) > 0:
            col = numeric_cols[0]
            value = df[col].max()

            return {
                "reply": f"Highest {col} is {value}"
            }

    # If user asks average
    if "average" in message or "mean" in message:

        numeric_cols = df.select_dtypes(include="number").columns

        if len(numeric_cols) > 0:
            col = numeric_cols[0]
            value = df[col].mean()

            return {
                "reply": f"Average {col} is {round(value,2)}"
            }

    return {
        "reply": f"Available columns: {', '.join(columns)}"
    }