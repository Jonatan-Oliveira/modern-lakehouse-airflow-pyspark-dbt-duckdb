# sharepoint_to_local.py
# Operador para sincronizar arquivos do SharePoint para o sistema de arquivos local
# Adaptado do padrão 'SharepointToGCS' de elite

from airflow.models import BaseOperator
from hooks.sharepoint import SharepointHook
from concurrent.futures import ThreadPoolExecutor
from typing import Any
import os
import requests
import time

class SharepointToLocalOperator(BaseOperator):
    template_fields = ('local_dest_path',)

    def __init__(
            self,
            *,
            sharepoint_conn_id: str = 'sharepoint_default',
            site_project: str,
            folder_url_sharepoint: str,
            local_dest_path: str,
            parallel_threads: int = 5,
            retry_limit: int = 3,
            **kwargs: Any,
    ) -> None:
        super().__init__(**kwargs)
        self.sharepoint_conn_id = sharepoint_conn_id
        self.site_project = site_project
        self.folder_url_sharepoint = folder_url_sharepoint
        self.local_dest_path = local_dest_path
        self.parallel_threads = parallel_threads
        self.retry_limit = retry_limit

    def execute(self, context) -> None:
        hook = SharepointHook(sharepoint_conn_id=self.sharepoint_conn_id)
        
        self.log.info(f"Sincronizando SharePoint: {self.folder_url_sharepoint} -> {self.local_dest_path}")
        
        if not os.path.exists(self.local_dest_path):
            os.makedirs(self.local_dest_path, exist_ok=True)

        self.sync_folder(hook, self.folder_url_sharepoint, self.local_dest_path)
        self.log.info("Sincronização SharePoint concluída com sucesso!")

    def execute_with_retry(self, func, *args, **kwargs):
        for attempt in range(self.retry_limit):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                if attempt < self.retry_limit - 1:
                    time.sleep(2 ** attempt)
                    continue
                raise e

    def process_single_file(self, file, hook, local_path):
        file_url = file.get('ServerRelativeUrl')
        file_name = file.get('Name')
        self.log.info(f"Baixando: {file_name}")

        content = self.execute_with_retry(
            hook.download_file,
            site_project=self.site_project,
            file_url_sharepoint=file_url
        )

        full_local_path = os.path.join(local_path, file_name)
        with open(full_local_path, 'wb') as f:
            f.write(content)
        self.log.info(f"Salvo em: {full_local_path}")

    def sync_folder(self, hook, folder_url, local_path):
        # Sincroniza arquivos da pasta atual
        files = self.execute_with_retry(hook.list_files, site_project=self.site_project, folder_url=folder_url)
        
        self.log.info(f"Foram encontrados {len(files)} arquivos na pasta '{folder_url}'")
        
        if files:
            with ThreadPoolExecutor(max_workers=self.parallel_threads) as executor:
                for file in files:
                    executor.submit(self.process_single_file, file, hook, local_path)

        # Recursividade: Sincroniza subpastas
        folders = self.execute_with_retry(hook.list_folders, site_project=self.site_project, folder_url=folder_url)
        self.log.info(f"Foram encontradas {len(folders)} subpastas em '{folder_url}'")
        for folder in folders:
            subfolder_url = folder.get('ServerRelativeUrl')
            subfolder_name = folder.get('Name')
            if subfolder_name == 'Forms': continue
            
            new_local_path = os.path.join(local_path, subfolder_name)
            os.makedirs(new_local_path, exist_ok=True)
            self.sync_folder(hook, subfolder_url, new_local_path)
