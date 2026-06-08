import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), '..', '..'))

from shared.data_utils import sum_values
from hyper.contrib import HTTP20Adapter
import requests


def challenge24(page):
    url = "https://www.python-spider.com/api/challenge24"
    payload = f"page={page}"
    session = requests.session()
    headers = {
        'content-type': 'application/x-www-form-urlencoded; charset=UTF-8'
    }
    session.headers = headers
    session.mount(url, HTTP20Adapter())
    response = session.request("POST", url, data=payload)
    return response.json()


def run():
    data_num = 0
    for page in range(1, 101):
        response_json = challenge24(page)
        data_list = response_json.get('data')
        print(data_list)
        data_num += sum_values(data_list)
        print(data_num)


if __name__ == '__main__':
    run()
