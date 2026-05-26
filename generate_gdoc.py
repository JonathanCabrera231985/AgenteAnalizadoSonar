import sys
import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

def update_doc_with_formatting(html_file_path, doc_id):
    creds_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gcp_credentials.json')
    
    if not os.path.exists(creds_path):
        print(f"Error: Credentials file not found at {creds_path}", file=sys.stderr)
        sys.exit(1)
        
    creds = service_account.Credentials.from_service_account_file(
        creds_path,
        scopes=['https://www.googleapis.com/auth/drive']
    )
    
    drive_service = build('drive', 'v3', credentials=creds)
    
    # Subir el HTML como MediaBody. Google Drive se encarga de parsear el HTML
    # y convertirlo en estructura de Google Docs manteniendo tablas, colores y encabezados.
    media = MediaFileUpload(html_file_path, mimetype='text/html', resumable=True)
    
    try:
        updated_file = drive_service.files().update(
            fileId=doc_id,
            media_body=media
        ).execute()
        print(f"Success! Document formatted and updated: https://docs.google.com/document/d/{doc_id}/edit")
    except Exception as e:
        print(f"Error updating Google Doc formatting: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python generate_gdoc.py <path_to_html_file> <document_id>")
        sys.exit(1)
        
    html_file = sys.argv[1]
    doc_id = sys.argv[2]
    
    if not os.path.exists(html_file):
        print(f"Error: HTML file not found at {html_file}", file=sys.stderr)
        sys.exit(1)
        
    update_doc_with_formatting(html_file, doc_id)
