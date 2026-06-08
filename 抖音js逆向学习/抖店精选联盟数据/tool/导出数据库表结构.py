import settings
import os
import subprocess

PATH_STR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))


def export_database_table_structure(host, user, password, db, path):
    cmd = [
        'mysqldump', '--column-statistics=0',
        '-h', host,
        f'-u{user}',
        f'-p{password}',
        '-d', db,
    ]
    with open(path, 'w') as outfile:
        result = subprocess.run(cmd, stdout=outfile, stderr=subprocess.PIPE)
    print(result.returncode)


def daduoduo_tabel():
    host = settings.mysql_server_baiyin.get('host')
    user = settings.mysql_server_baiyin.get('user')
    password = settings.mysql_server_baiyin.get('password')
    db = settings.mysql_server_baiyin.get('db')
    path_dir = f'{PATH_STR}/sql/baiyin/{db}.sql'
    export_database_table_structure(host, user, password, db, path_dir)


if __name__ == '__main__':
    daduoduo_tabel()
