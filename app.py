from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/greet', methods=['POST'])
def greet():
    name = request.form.get('name', '')
    return render_template('greet.html', name=name)

if __name__ == '__main__':
    # NOTE: debug=True is for development only
    # For production, use a proper WSGI server like Gunicorn with debug=False
    app.run(debug=True)
