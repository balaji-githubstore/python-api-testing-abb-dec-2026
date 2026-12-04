from config.configuration import Configuration
from urllib.parse import urljoin
import requests


class BaseService:

    def __init__(self):
        self.base_url = Configuration.get_base_url()
        self.timeout = float(Configuration.get_timeout())
        self.session = requests.session()

        self.session.headers.update(
            {
                "api_key": Configuration.get_api_key(),
                "Content-Type": "application/json"
            }
        )

    def send_request(self, method, resource, **kwargs):
        url = urljoin(self.base_url, resource)
        response = self.session.request(
            method=method, url=url, timeout=self.timeout, **kwargs)
        return response

    def get(self, resource, **kwargs):
        return self.send_request("GET", resource, **kwargs)

    def post(self, resource, **kwargs):
        return self.send_request("POST", resource, **kwargs)

    def put(self, resource, **kwargs):
        return self.send_request("PUT", resource, **kwargs)

    def delete(self, resource, **kwargs):
        return self.send_request("DELETE", resource, **kwargs)
