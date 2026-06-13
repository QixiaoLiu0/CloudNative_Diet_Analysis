from azure.storage.blob import BlobServiceClient

def init_mock_cloud_storage():
    # 微软官方唯一指定的 Azurite 默认真实密钥 (已准确指向你的 10002 端口)
    connect_str = "DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;BlobEndpoint=http://127.0.0.1:10002/devstoreaccount1;"
    
    print("Connecting to Azurite Blob Storage on port 10002...")
    blob_service_client = BlobServiceClient.from_connection_string(connect_str)
    
    container_name = 'datasets'
    
    try:
        container_client = blob_service_client.create_container(container_name)
        print(f"Container '{container_name}' created successfully.")
    except Exception:
        print(f"Container '{container_name}' already exists. Reusing it.")
        container_client = blob_service_client.get_container_client(container_name)
        
    blob_name = 'All_Diets.csv'
    blob_client = container_client.get_blob_client(blob_name)
    
    print(f"Uploading {blob_name} to mock cloud storage...")
    with open(blob_name, "rb") as data:
        blob_client.upload_blob(data, overwrite=True)
    
    print("Upload completed! File is now in simulated Azure Blob Storage.")

if __name__ == "__main__":
    init_mock_cloud_storage()