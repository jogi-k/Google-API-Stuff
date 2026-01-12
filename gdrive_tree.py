
from googleapiclient.discovery import build
from google.oauth2 import service_account

folder_id = "xxxxxxxxxxxxxx"  

scopes = ['https://www.googleapis.com/auth/drive.readonly']
certificate_file = "credentials.json"



def main():
    
    creds = service_account.Credentials.from_service_account_file(certificate_file, scopes = scopes )

    service = build('drive', 'v3', credentials=creds)

    # flat( service, folder_id)
    print_google_drive_tree( service , folder_id, indent = '' )

def flat( service , folder_id ):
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




def print_google_drive_tree( service , folder_id, indent = '' ):
    
    query  = f"'{folder_id}' in parents and trashed = false"
    results = service.files().list(
        q=query,
        fields="files(id, name, mimeType)"
    ).execute()
    items = results.get('files', [])

    for i, item in enumerate(items):
        is_last = (i==len(items)-1)


        prefix = '├─' if is_last else '└─'

        print(f"{indent}{prefix}{item['name']} : {item['mimeType']}")

        if item['mimeType'] == 'application/vnd.google-apps.folder':
            new_indent = indent + ('   ' if is_last else '|   ')
            print_google_drive_tree( service, item['id'], new_indent)


if __name__ == '__main__':
    main()

