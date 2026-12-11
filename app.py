from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/display')
def display():
    if request.method == 'GET':
        investment = float(request.args.get('investment'))
        interest_rate = float(request.args.get('interest_rate'))
        years = int(request.args.get('years'))


        value = round((investment * (( 1 + (interest_rate / 100)) ** years)), 2)

    return render_template('display.html', investment=investment, interest_rate=interest_rate, years=years, value=value)

if __name__ == '__main__':
    app.run()
