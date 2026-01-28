from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email,Length,EqualTo

class RegisterForm(FlaskForm):
    username=StringField('User Name',validators=[DataRequired(),Length(min=2,max=20)])
    email=StringField('Email',validators=[DataRequired(),Email()])
    password=StringField('Password',validators=[DataRequired(),Length(min=6)])
    confirm_password=StringField('Confirm Password',validators=[DataRequired(),Length(min=6),EqualTo('password')])
    submit=SubmitField('Sign Up')