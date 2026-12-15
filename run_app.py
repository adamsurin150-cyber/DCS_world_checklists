import os
import sys
import threading
import time
import webbrowser

os.environ['STREAMLIT_SERVER_PORT'] = '8501'
os.environ['STREAMLIT_SERVER_ADDRESS'] = '127.0.0.1'
os.environ['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'
os.environ['STREAMLIT_SERVER_HEADLESS'] = 'true'

from streamlit.web import cli as stcli

if getattr(sys, 'frozen', False):
    base = sys._MEIPASS
else:
    base = os.path.dirname(os.path.abspath(__file__))

os.chdir(base)
app_path = os.path.join(base, 'app.py')

def open_browser():
    time.sleep(5)

webbrowser.open('http://127.0.0.1:8501')

threading.Thread(target=open_browser, daemon=True).start()

sys.argv = [
    'streamlit', 'run', app_path,
    '--server.port=8501',
    '--server.address=127.0.0.1',
    '--server.headless=true',
    '--browser.gatherUsageStats=false',
    '--global.developmentMode=false',
]
stcli.main()