import requests
class RequestUtil:
    def get(self,url,params=None):
        return requests.get(url,params=params)
    def post(self,url,json_data=None):
        return requests.post(url,json=json_data)