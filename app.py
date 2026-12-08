from datetime import datetime
from zoneinfo import ZoneInfo

from astral import Observer
from astral.sun import sun
from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    return 'Hello, World!'


@app.route('/sun')
def sun_times():
    timezone = ZoneInfo('America/Los_Angeles')
    today = datetime.now(timezone).date()
    san_jose = Observer(latitude=37.34, longitude=-121.89)
    times = sun(san_jose, date=today, tzinfo=timezone)
    return {
        'place': 'San Jose, CA',
        'date': today.isoformat(),
        'sunrise': times['sunrise'].strftime('%I:%M %p'),
        'sunset': times['sunset'].strftime('%I:%M %p'),
    }
