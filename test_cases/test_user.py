import requests
import allure
from utils.request_util import RequestUtil

req = RequestUtil()

@allure.feature("用户模块")
class TestUser:
    @allure.story("获取用户信息")
    @allure.title("查询ID为1的用户")
    def test_get_user_by_id(self):
        url = "https://jsonplaceholder.typicode.com/users/1"
        response = requests.get(url)   # 或者使用 req.get(url)
        assert response.status_code == 200
        assert response.json()["id"] == 1