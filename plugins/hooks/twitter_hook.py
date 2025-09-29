import requests
import json

class TwitterHook:
    def __init__(self, start_time, end_time, query):
        self.start_time = start_time
        self.end_time = end_time
        self.query = query
        self.base_url = "https://labdados.com"

    def create_url(self):
        tweet_fields = "tweet.fields=author_id,conversation_id,created_at,id,in_reply_to_user_id,public_metrics,lang,text"
        user_fields = "expansions=author_id&user.fields=id,name,username,created_at"
        url = f"{self.base_url}/2/tweets/search/recent?query={self.query}&{tweet_fields}&{user_fields}&start_time={self.start_time}&end_time={self.end_time}"
        return url

    def connect_to_endpoint(self, url):
        response = requests.get(url)
        response.raise_for_status()  # lança erro se não for 200
        return response

    def paginate(self, url):
        results = []
        next_token = None
        contador = 0
        while contador < 100:
            paged_url = url if not next_token else f"{url}&next_token={next_token}"
            response = self.connect_to_endpoint(paged_url)
            json_data = response.json()
            results.append(json_data)
            next_token = json_data.get("meta", {}).get("next_token")
            if not next_token:
                break
            contador += 1
        return results

    def run(self):
        url = self.create_url()
        return self.paginate(url)
