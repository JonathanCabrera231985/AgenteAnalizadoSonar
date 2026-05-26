import os
import sys
from google.oauth2 import service_account
from googleapiclient.discovery import build

def clean_drive():
    creds_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gcp_credentials.json')
    creds = service_account.Credentials.from_service_account_file(
        creds_path,
        scopes=['https://www.googleapis.com/auth/drive']
    )
    service = build('drive', 'v3', credentials=creds)

    print("Buscando archivos en la cuenta de servicio...")
    results = service.files().list(pageSize=100, fields="nextPageToken, files(id, name)").execute()
    items = results.get('files', [])

    if not items:
        print('No se encontraron archivos. La cuenta ya está limpia.')
    else:
        for item in items:
            try:
                service.files().delete(fileId=item['id']).execute()
                print(f"Borrado exitosamente: {item['name']} ({item['id']})")
            except Exception as e:
                print(f"Error al borrar {item['name']}: {e}")
                
if __name__ == '__main__':
    clean_drive()
