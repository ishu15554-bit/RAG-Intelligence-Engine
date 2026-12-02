
import requests
import os
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


def create_embedding(text_list):
    url = "http://localhost:11434/api/embed"

    all_embeddings = []
    batch_size = 5

    for i in range(0, len(text_list), batch_size):
        batch = text_list[i:i + batch_size]

        r = requests.post(
            url,
            json={
                "model": "bge-m3",
                "input": batch
            },
            timeout=180
        )

        r.raise_for_status()
        data = r.json()
        all_embeddings.extend(data["embeddings"])

        print(f"Embedded: {min(i + batch_size, len(text_list))}/{len(text_list)}")

    return all_embeddings


# Joblib cache
if os.path.exists("embeddings_df.joblib"):

    print("Loading saved DataFrame...")
    df = joblib.load("embeddings_df.joblib")

    print("DataFrame loaded successfully!")

else:

    jsons = os.listdir("jsons")
    my_dicts = []
    chunk_id = 0

    for json_file in jsons:

        with open(f"jsons/{json_file}", encoding="utf-8") as f:
            content = json.load(f)

        print(f"Creating Embeddings for {json_file}")

        embeddings = create_embedding(
            [c["text"] for c in content["chunks"]]
        )

        for i, chunk in enumerate(content["chunks"]):
            chunk["chunk_id"] = chunk_id
            chunk["embedding"] = embeddings[i]

            chunk_id += 1
            my_dicts.append(chunk)

    

    df = pd.DataFrame.from_records(my_dicts)

    # Save DataFrame using Joblib
    joblib.dump(df, "embeddings_df.joblib")

    print("DataFrame saved successfully!")


