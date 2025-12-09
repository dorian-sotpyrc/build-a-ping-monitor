import os
import sys

def ping(host):
    response = os.system(f'ping -c 1 {host}')
    return response == 0

if __name__ == '__main__':
    host = sys.argv[1] if len(sys.argv) > 1 else 'google.com'
    print(f'{host} is {