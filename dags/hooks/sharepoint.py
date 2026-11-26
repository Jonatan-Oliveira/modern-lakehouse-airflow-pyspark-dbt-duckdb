# sharepoint.py
# Hook customizado para integração com Microsoft SharePoint / Graph API
# Replicado do Padrão de Arquitetura de elite

import requests
import json
from airflow.hooks.http_hook import HttpHook

class SharepointHook(HttpHook):
    def __init__(self, sharepoint_conn_id: str, method: str = 'GET') -> None:
        super().__init__(method=method, http_conn_id=sharepoint_conn_id)
        self.token = None

    def _get_conn_credentials(self):
        conn = self.get_connection(self.http_conn_id)
        credentials = json.loads(conn.extra)
        
        # Atributos exigidos para OAuth2 do Azure/SharePoint
        self.client_id = credentials.get('client_id')
        self.client_secret = credentials.get('client_secret')
        self.target_host = credentials.get('target_host') # Ex: seu-portal.sharepoint.com
        self.tenant_id = credentials.get('tenant_id')

    def _get_authorization_token(self) -> str:
        if self.token:
            return self.token

        self._get_conn_credentials()
        url = f"https://accounts.accesscontrol.windows.net/{self.tenant_id}/tokens/OAuth/2"
        
        payload = {
            'grant_type': 'client_credentials',
            'client_id': f"{self.client_id}@{self.tenant_id}",
            'client_secret': self.client_secret,
            'resource': f'00000003-0000-0ff1-ce00-000000000000/{self.target_host}@{self.tenant_id}',
        }
        
        response = requests.post(url, data=payload)
        response.raise_for_status()
        self.token = response.json().get('access_token')
        return self.token

    def list_folders(self, site_project, folder_url):
        token = self._get_authorization_token()
        url = f"https://{self.target_host}/sites/{site_project}/_api/web/GetFolderByServerRelativeUrl('{folder_url}')/Folders"
        headers = {
            'Authorization': f'Bearer {token}',
            'Accept': 'application/json;odata=verbose'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json().get('d', {}).get('results', [])

    def list_files(self, site_project, folder_url):
        token = self._get_authorization_token()
        url = f"https://{self.target_host}/sites/{site_project}/_api/web/GetFolderByServerRelativeUrl('{folder_url}')/Files"
        headers = {
            'Authorization': f'Bearer {token}',
            'Accept': 'application/json;odata=verbose'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json().get('d', {}).get('results', [])

    def download_file(self, site_project, file_url_sharepoint):
        token = self._get_authorization_token()
        
        if not file_url_sharepoint.startswith('/'):
            file_url_sharepoint = '/' + file_url_sharepoint

        url = f"https://{self.target_host}/sites/{site_project}/_api/web/GetFileByServerRelativeUrl('{file_url_sharepoint}')/$value"
        
        headers = {
            'Authorization': f'Bearer {token}',
            'Accept': 'application/json;odata=verbose'
        }

        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.content
