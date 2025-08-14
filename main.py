from flask import Flask, render_template

app = Flask(__name__)
# ----------------------main page----------------------
@app.route('/')
def index():
    return render_template('index.html', title='Home Page') 


# ----------------------admin----------------------

#admin login page
@app.route('/admin/')
def admin_index():
    return render_template('admin/index.html', title='Admin Index')


# ----------------------user----------------------

#user login page
@app.route('/user/')
def user_index():
    return render_template('user/index.html', title='User Index')


# ----------------------main function----------------------
if __name__ == '__main__':
    app.run(debug=True)
