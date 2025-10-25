import requests, sys, time
base = sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:5000'
endpoints = ['/','/login','/upload','/beacon']
print('Recon target:', base)
for e in endpoints:
    try:
        r = requests.get(base+e, timeout=3)
        print(e, r.status_code)
        time.sleep(0.5)
    except Exception as ex:
        print('err', e, ex)
