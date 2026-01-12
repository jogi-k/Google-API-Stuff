from googleapiclient.discovery import build
from google.oauth2 import service_account

folder_id = "xxxxxxxxxxxxx"

scopes = ["https://www.googleapis.com/auth/drive"]

certificate_file = "credentials.json"

def authenticate():
    creds = service_account.Credentials.from_service_account_file(certificate_file, scopes = scopes )
    return creds

def upload_file( file_path ):

    creds = authenticate()
    service = build('drive','v3', credentials=creds)

    file_metadata = {
        'name' : "Hello",
        'parents' : [folder_id]
    }

    file = service.files().create(
        body=file_metadata,
        media_body = file_path
    ).execute()

upload_file("bild.jpg")

