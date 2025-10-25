import subprocess, time, os, json, argparse
parser = argparse.ArgumentParser()
parser.add_argument('--run', required=True, help='run id folder name')
parser.add_argument('--target', default='http://127.0.0.1:5000')
args = parser.parse_args()

runs_dir = os.path.join('runs')
os.makedirs(runs_dir, exist_ok=True)
rid = args.run
out_path = os.path.join(runs_dir, rid + '.json')
timeline = []

def stamp(action):
    t = time.time()
    timeline.append({'ts': t, 'action': action})
    print('[*]', action, t)

# Recon
stamp('recon_start')
subprocess.run(['python','offense/recon.py', args.target])
stamp('recon_end')

# Exploit SQLi
stamp('exploit_sqli_start')
subprocess.run(['python','offense/exploit_sqli.py', args.target])
stamp('exploit_sqli_end')

# Beacon (run short)
stamp('beacon_start')
subprocess.run(['python','offense/beacon.py', args.target, '2', '4'])
stamp('beacon_end')

# Save timeline
with open(out_path,'w') as fh:
    json.dump(timeline, fh, indent=2)
print('Saved run to', out_path)
