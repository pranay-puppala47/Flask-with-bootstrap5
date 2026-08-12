from flask import Flask,render_template,request,url_for,redirect
from flask_wtf import FlaskForm
import os
from wtforms import StringField, PasswordField,SubmitField
from wtforms.validators import DataRequired,Email
app=Flask(__name__)
app.config['SECRET_KEY']="pranaypuppala"
class LoginForm(FlaskForm):
    email=StringField('Email',validators=[DataRequired(),Email()])
    password=PasswordField('Password',validators=[DataRequired()])
    submit=SubmitField('Login')
@app.route('/',methods=['GET','POST'])
def login_page():
    form = LoginForm()
    if form.validate_on_submit():
        print(form.email.data)
        print(form.password.data)
        return redirect(url_for('home_page'))
    return render_template('login.html',form=form)
@app.route('/home')
def home_page():
    return render_template('home.html')
if __name__=='__main__':
    app.run(debug=True)