import time, json, argparse, re, os
parser = argparse.ArgumentParser()
parser.add_argument('--log', required=True, help='path to app/access.log')
parser.add_argument('--out', required=True, help='alerts output json file')
parser.add_argument('--poll', type=float, default=1.0)
args = parser.parse_args()

patterns = [
    (re.compile(r"union select", re.IGNORECASE), 'SQL_INJECTION'),
    (re.compile(r"or\s+1=1", re.IGNORECASE), 'SQL_INJECTION'),
    (re.compile(r"\.php\b|\.exe\b|\.sh\b", re.IGNORECASE), 'SUSPICIOUS_UPLOAD'),
]

def tail(f):
    f.seek(0,2)
    while True:
        line = f.readline()
        if not line:
            time.sleep(0.5); continue
        yield line

seen_alerts = []
def write_alert(a):
    seen_alerts.append(a)
    with open(args.out, 'w') as fh:
        json.dump(seen_alerts, fh, indent=2)

print('Watching log:', args.log)
# wait for file
while not os.path.exists(args.log):
    print('waiting for log to exist...', args.log)
    time.sleep(0.5)

with open(args.log,'r', encoding='utf-8') as f:
    for line in tail(f):
        try:
            j = json.loads(line)
        except:
            continue
        path = j.get('path','')
        params = json.dumps(j.get('params',''))
        text = path + ' ' + params
        for patt, name in patterns:
            if patt.search(text):
                alert = {'ts': time.time(), 'type': name, 'entry': j}
                print('ALERT', alert)
                write_alert(alert)
