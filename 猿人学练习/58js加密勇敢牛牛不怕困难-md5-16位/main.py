import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), '..', '..'))

from shared.crypto_utils import md5_hex
from shared.crypto_utils import md5_hex_16
from shared.data_utils import sum_values
import json
import requests






def challenge58(page, token):
    url = "https://www.python-spider.com/api/challenge58"
    payload = f"page={page}&token={token}"
    session = requests.session()
    headers = {
        'content-type': 'application/x-www-form-urlencoded; charset=UTF-8'
    }
    session.headers = headers
    response = session.request("POST", url, data=payload)
    return response.text


def run():
    data_num = 0
    for page in range(1, 101):
        safe = md5_hex_16(str(page))
        res_dict = json.loads(challenge58(page, safe))
        data_list = res_dict.get('data')
        data_num += sum_values(data_list)
        print(data_num)
    print(data_num)


if __name__ == '__main__':
    run()
