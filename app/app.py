from flask import Flask, request, jsonify, render_template_string
import logging, os, json

app = Flask(__name__)
LOGFILE = os.path.join(os.path.dirname(__file__), 'access.log')

logger = logging.getLogger('access')
logger.setLevel(logging.INFO)
fh = logging.FileHandler(LOGFILE)
fh.setFormatter(logging.Formatter('%(message)s'))
logger.addHandler(fh)

DATA_STORE = {'users': {'alice':'password123'}, 'secrets': ['FLAG{dummy_secret_1}', 'FLAG{dummy_secret_2}']}

def log_request(path, method, params, remote='127.0.0.1'):
    entry = {'ts': __import__('time').time(), 'path': path, 'method': method, 'params': params, 'remote': remote}
    logger.info(json.dumps(entry))

@app.route('/')
def index():
    return render_template_string('<h3>RedBlue-Lite vulnerable app</h3><p>/login, /upload, /beacon</p>')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username','')
        password = request.form.get('password','')
        log_request('/login','POST', {'username': username})
        low = username.lower()
        if 'union select' in low or "' or '1'='1" in low or 'or 1=1' in low:
            return jsonify({'status':'injection_detected','leak': DATA_STORE['secrets']}), 200
        if username in DATA_STORE['users'] and DATA_STORE['users'][username]==password:
            return jsonify({'status':'ok'})
        return jsonify({'status':'fail'}), 401
    else:
        log_request('/login','GET', {})
        return '''<form method="post"><input name="username"><input name="password"><input type="submit"></form>'''

@app.route('/upload', methods=['GET','POST'])
def upload():
    log_request('/upload', request.method, {'filename': request.files.get('file').filename if 'file' in request.files else None})
    if request.method=='POST':
        f = request.files.get('file')
        if not f:
            return 'no file', 400
        filename = f.filename
        path = os.path.join(os.path.dirname(__file__), 'uploads')
        os.makedirs(path, exist_ok=True)
        f.save(os.path.join(path, filename))
        return 'uploaded', 200
    return '''<form method="post" enctype="multipart/form-data"><input type="file" name="file"><input type="submit"></form>'''

@app.route('/beacon', methods=['GET'])
def beacon():
    log_request('/beacon','GET', {})
    return 'pong', 200

if __name__ == '__main__':
    print('Starting vulnerable app on http://127.0.0.1:5000')
    app.run(debug=False)
