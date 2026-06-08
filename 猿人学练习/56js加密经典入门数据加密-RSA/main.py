import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), '..', '..'))

from shared.data_utils import sum_values
import json

from rsa_encrypt import RsaUtil
import requests


def decrypt_res(response_json):
    rsa = RsaUtil()
    decrypt_result = rsa.decrypt_by_private_key(response_json.get('result'))
    return decrypt_result


def challenge56(page):
    url = "https://www.python-spider.com/api/challenge56"
    payload = f"page={page}"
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
        response_json = challenge56(page)
        decrypt_result = decrypt_res(response_json)
        data_list = json.loads(decrypt_result).get('data')
        data_list_num = [int(d['value']) for d in data_list]
        data_num += sum_values(data_list)
        print(data_list_num, page)
        print(data_num)
    print(data_num)


if __name__ == '__main__':
    run()
