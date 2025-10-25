import requests, time, sys
base = sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:5000'
interval = int(sys.argv[2]) if len(sys.argv)>2 else 5
rounds = int(sys.argv[3]) if len(sys.argv)>3 else 6
for i in range(rounds):
    try:
        r = requests.get(base+'/beacon', timeout=3)
        print('beacon', i, r.status_code)
    except Exception as e:
        print('err', e)
    time.sleep(interval)
