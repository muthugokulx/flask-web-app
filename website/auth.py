from flask import Blueprint, render_template,  request

auth = Blueprint("auth", __name__)

@auth.route('/login', methods =['GET', 'POST'])
def login():
    return render_template("login.html")

@auth.route('/logout')
def logout():
    return "<p>Logout</p>"

@auth.route('/signup',methods = ['GET', 'POST'])
def signup():
    if request.method == "POST" :
        email = request.form.get('email')
        firstName = request.form.get('firstName')
        password1 = request.form.get('password1')
        password2 = request.form.get('password2')

        if len(email) < 4 :
            pass
        if len(firstName) < 4 :
            pass
        if password1 != password2 :
            pass
        if len(password1) < 4 :
            pass
        else:
            #Create New User Account
            pass

    return render_template("sign_up.html")