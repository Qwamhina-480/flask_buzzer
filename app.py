from flask import Flask
from gpiozero import Buzzer

buzzer = Buzzer(27)

app = Flask(__name__)



@app.route('/')
def index():
    return "It works!!!"


@app.route('/buzzer/on')
def buzzer_on():
    buzzer.on()
    return "Buzzer ON"


@app.route('/buzzer/off')
def buzzer_off():
    buzzer.off()
    return "Buzzer OFF"



if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')