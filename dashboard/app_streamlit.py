import streamlit as st, json, os, time
st.title('RedBlue-Lite Dashboard')
alerts_file = st.text_input('Alerts file path', value='alerts.json')
if os.path.exists(alerts_file):
    alerts = json.load(open(alerts_file))
else:
    alerts = []
if alerts:
    st.subheader('Alerts')
    st.table([{ 'ts': round(a['ts'],3), 'type': a['type'], 'path': a['entry'].get('path') } for a in alerts])
else:
    st.write('No alerts yet.')
runs_dir = 'runs'
if os.path.exists(runs_dir):
    st.subheader('Runs')
    files = os.listdir(runs_dir)
    for f in files:
        st.write(f)
        if st.button('Show '+f):
            st.code(open(os.path.join(runs_dir,f)).read())
