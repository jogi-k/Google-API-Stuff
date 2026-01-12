
from googleapiclient.discovery import build
from google.oauth2 import service_account

folder_id = "xxxxxxxxxxxxxxx"   

scopes = ['https://www.googleapis.com/auth/drive.readonly']
certificate_file = "credentials.json"



def main():
    
    creds = service_account.Credentials.from_service_account_file(certificate_file, scopes = scopes )

    service = build('drive', 'v3', credentials=creds)

    query = f"'{folder_id}' in parents"
    # Call the Drive v3 API
    results = service.files().list( q = query, fields="nextPageToken, files(id, name)").execute()
    items = results.get('files', [])

    if not items:
        print('No files found.')
    else:
        print('Files:')
        for item in items:
            print(u'{0} ({1})'.format(item['name'], item['id']))



if __name__ == '__main__':
    main()

