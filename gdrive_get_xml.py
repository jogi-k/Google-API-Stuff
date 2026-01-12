
import io 
import os
from googleapiclient.discovery import build
from google.oauth2 import service_account
from googleapiclient.http import MediaIoBaseDownload


folder_id = "xxxxxxxxxx"   

scopes = ['https://www.googleapis.com/auth/drive.readonly']
certificate_file = "credentials.json"



def main():
    
    creds = service_account.Credentials.from_service_account_file(certificate_file, scopes = scopes )

    service = build('drive', 'v3', credentials=creds)

    # flat( service, folder_id)
    # print_google_drive_tree( service , folder_id, indent = '' )
    download_xml_files_from_gdrive( service , folder_id, local_path= "./down" )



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


def download_xml_files_from_gdrive( service , folder_id, local_path = '.' ):
    
    query  = f"'{folder_id}' in parents and trashed = false"
    results = service.files().list(
        q=query,
        fields="files(id, name, mimeType)"
    ).execute()
    items = results.get('files', [])
    print(f"Query done...")

    for item in items:
        file_id = item['id']
        file_name = item['name'] 
        mime_type = item['mimeType']

        if mime_type == 'text/xml':
            print(f"downloading XML : {file_name}")
            request = service.files().get_media( fileId = file_id)

            fh = io.FileIO(f"{local_path}/{file_name}", "wb")
            downloader = MediaIoBaseDownload (fh, request)

            done = False
            while done is False:
                status, done = downloader.next_chunk()
            print(f"Erfolgreich gespeichert: {file_name}")

        elif mime_type == 'application/vnd.google-apps.folder':
            new_localpath= f"{local_path}/{file_name}"
            os.makedirs(new_localpath, exist_ok=True)
            print(f"Create Dir {new_localpath}")
            download_xml_files_from_gdrive( service, file_id, new_localpath )



if __name__ == '__main__':
    main()

