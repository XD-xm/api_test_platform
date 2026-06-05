import pytest
import allure
from utils.request_util import RequestUtil
from utils.excel_util import get_user_data

req = RequestUtil()


@allure.feature("用户数据驱动测试")
class TestUserDataDriven:
    @allure.story("验证用户名正确性")
    @pytest.mark.parametrize("user_id, expected_name", get_user_data())
    def test_get_user_name(self, user_id, expected_name):
        url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
        res = req.get(url)

        assert res.status_code == 200
        assert res.json()["name"] == expected_name
        print(f"用户{user_id}测试通过！")