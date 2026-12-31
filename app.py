from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
@app.route('/dashboard.html')
def dashboard():
    return render_template('dashboard.html')

@app.route('/service.html')
def service():
    return render_template('service.html')

@app.route('/stores.html')
def stores():
    return render_template('stores.html')

@app.route('/admin.html')
def admin():
    return render_template('admin.html')

if __name__ == '__main__':
    app.run(debug=True)
