from ping_monitor import ping

if __name__ == '__main__':
    print('Pinging google.com...')
    if ping('google.com'):
        print('Host is reachable.')
    else:
        print('Host is not reachable.')