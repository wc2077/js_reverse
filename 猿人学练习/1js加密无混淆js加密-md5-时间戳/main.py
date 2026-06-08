import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), '..', '..'))

from shared.crypto_utils import base64_encode
from shared.crypto_utils import md5_hex
from shared.data_utils import sum_values
import requests
import time






def challenge1(page, safe, timestamp):
    url = "https://www.python-spider.com/api/challenge1"
    payload = f"page={page}"
    headers = {
        'safe': safe,
        'timestamp': timestamp,
    }
    response = requests.request("POST", url, headers=headers, data=payload)
    return response.json()


def run():
    data_num = 0
    for page in range(1, 101):
        timestamp = str(int(time.time()))
        a_timestamp = '9622' + timestamp
        print(a_timestamp)
        base64_str = base64_encode(a_timestamp)
        safe = md5_hex(base64_str)
        res_dict = challenge1(page, safe, timestamp)
        data_list = res_dict.get('data')
        data_num += sum_values(data_list)
        print(data_num)
    print(data_num)


if __name__ == '__main__':
    run()
