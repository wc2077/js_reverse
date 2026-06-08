import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), '..', '..'))

from shared.crypto_utils import base64_encode
from shared.data_utils import sum_values
import requests
import json




def challenge54(page):
    token = base64_encode(str(page))
    url = "https://www.python-spider.com/api/challenge54"
    payload = f"page={page}&token={token}"
    session = requests.session()
    headers = {
        'content-type': 'application/x-www-form-urlencoded; charset=UTF-8'
    }
    session.headers = headers
    response = session.request("POST", url, data=payload)
    return response.json()


def run():
    data_num = 0
    for page in range(1, 101):
        res_dict = challenge54(page)
        data_list = res_dict.get('data')
        print(data_list)
        data_num += sum_values(data_list)
        print(data_num)
    print(data_num)


if __name__ == '__main__':
    run()
