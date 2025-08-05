from fastapi import FastAPI, HTTPException
import pandas as pd
from pathlib import Path
from openai import OpenAI
from clustering import radial_dr

app = FastAPI()

API_KEY_PATH = "/Users/sheshouzuorain/Documents/JT_linking/xiyu_api.txt"
with open(API_KEY_PATH, "r") as f:
    api_key = f.read().strip()

def load_data():
    file_path = Path("/Users/sheshouzuorain/Documents/JT_linking/backend/youtube_comments copy.csv")
    if not file_path.exists():
        raise FileNotFoundError("CSV file not found!")
    df = pd.read_csv(file_path)
    return df.to_dict(orient="records")

@app.get("/process_comments")
def process_comments():
    try:
        data = load_data()
        texts = [item["Comment"] for item in data]
        
        openai_client = OpenAI(api_key=api_key)

        clusters, cluster_orders, cluster_topics, all_angles = radial_dr(texts, openai_client)

        for i, datum in enumerate(data):
            datum["cluster"] = cluster_orders[clusters[i]]
            datum["cluster_label"] = cluster_topics[clusters[i]]
            datum["angle"] = all_angles[i]

        return {"processed_data": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
