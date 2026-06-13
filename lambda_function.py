import pandas as pd
import io
import json
import os
from azure.storage.blob import BlobServiceClient

def process_nutritional_data_from_azurite():
    print("--- Serverless Function Triggered ---")
    
    connect_str = "DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;BlobEndpoint=http://127.0.0.1:10002/devstoreaccount1;"
    blob_service_client = BlobServiceClient.from_connection_string(connect_str)
    
    container_name = 'datasets'
    blob_name = 'All_Diets.csv'
    
    # 2. Extract
    print(f"[Extract] Fetching {blob_name} from Azurite...")
    blob_client = blob_service_client.get_blob_client(container=container_name, blob=blob_name)
    stream = blob_client.download_blob().readall()
    df = pd.read_csv(io.BytesIO(stream))
    
    # 3. Transform
    print("[Transform] Calculating average macronutrients...")
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
    avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()
    
    # 4. Load
    print("[Load] Saving results to simulated NoSQL storage...")
    os.makedirs('simulated_nosql', exist_ok=True)
    result_dict = avg_macros.reset_index().to_dict(orient='records')
    
    output_path = 'simulated_nosql/results.json'
    with open(output_path, 'w') as f:
        json.dump(result_dict, f, indent=4)
        
    print(f"Success! Data processed and stored securely in {output_path}")

if __name__ == "__main__":
    process_nutritional_data_from_azurite()