import google.generativeai as genai

from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

df = pd.read_csv("transactions.csv")

def categorize(description):
    prompt = f"Categorize this transaction: '{description}' into one of [Food, Bills, Shopping, Entertainment, Salary, Others]"
    response = model.generate_content(prompt)
    return response.text.strip()

df["Category"] = df["Description"].apply(categorize)
summary = df.groupby("Category")["Amount"].sum()
print("\n💰 Spending Summary:")
print(summary)
