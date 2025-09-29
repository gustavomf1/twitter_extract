from airflow.models import BaseOperator
from pathlib import Path
from os.path import join
import json
from hooks.twitter_hook import TwitterHook

class TwitterOperator(BaseOperator):
    template_fields = ["query", "file_path", "start_time", "end_time"]

    def __init__(self, file_path, start_time, end_time, query, **kwargs):
        super().__init__(**kwargs)
        self.file_path = file_path
        self.start_time = start_time
        self.end_time = end_time
        self.query = query

    def create_parent_folder(self):
        Path(self.file_path).parent.mkdir(parents=True, exist_ok=True)

    def execute(self, context):
        self.create_parent_folder()
        hook = TwitterHook(
            start_time=self.start_time,
            end_time=self.end_time,
            query=self.query
        )
        results = hook.run()
        with open(self.file_path, "w", encoding="utf-8") as f:
            for page in results:
                json.dump(page, f, ensure_ascii=False)
                f.write("\n")
        self.log.info(f"Dados salvos em {self.file_path}")
