import os
import sys
from google.oauth2 import service_account
from googleapiclient.discovery import build

creds_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gcp_credentials.json')
creds = service_account.Credentials.from_service_account_file(
    creds_path,
    scopes=['https://www.googleapis.com/auth/drive']
)
service = build('drive', 'v3', credentials=creds)

results = service.files().list(q="'me' in owners", pageSize=1000, fields="files(id, name)").execute()
items = results.get('files', [])

print(f"Found {len(items)} owned files.")
for item in items:
    try:
        service.files().delete(fileId=item['id']).execute()
        print(f"Deleted {item['name']}")
    except Exception as e:
        print(f"Failed to delete {item['name']}: {e}")

try:
    service.files().emptyTrash().execute()
    print("Trash emptied.")
except Exception as e:
    print(f"Error emptying trash: {e}")
