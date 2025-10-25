import json, argparse, os
parser = argparse.ArgumentParser()
parser.add_argument('--run', required=True)
parser.add_argument('--alerts', required=True)
parser.add_argument('--runsdir', default='runs')
args = parser.parse_args()

runfile = os.path.join(args.runsdir, args.run + '.json')
runs = json.load(open(runfile))
alerts = json.load(open(args.alerts)) if os.path.exists(args.alerts) else []

def first_alert_of_type(atype):
    for a in alerts:
        if a['type']==atype:
            return a
    return None

mapping = {'exploit_sqli_end':'SQL_INJECTION'}

results = []
for ev in runs:
    if ev['action'] in mapping:
        atype = mapping[ev['action']]
        a = first_alert_of_type(atype)
        if a:
            ttd = a['ts'] - ev['ts']
            results.append({'event': ev['action'], 'detected': True, 'ttd': ttd})
        else:
            results.append({'event': ev['action'], 'detected': False, 'ttd': None})

print('Evaluation results:'); print(json.dumps(results, indent=2))
