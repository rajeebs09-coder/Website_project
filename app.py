
from flask import Flask, render_template
app = Flask (__name__)
@app.route('/')
def homepage():
    return render_template('index.html')
@app.route('/api')
def api():
    return render_template('index_2.html')
if __name__ == '__main__':
    app.run(port=5100, host='0.0.0.0', debug=True)
    