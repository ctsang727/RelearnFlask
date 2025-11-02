from app import app
    # test
@app.route('/')
@app.route('/index')
def index():
    return "Hello, World!"


