from flask import Flask,render_template,flash,redirect,url_for
app=Flask(__name__)
app.config['SECRET_KEY']='9a821392d2832fcf6feff5e0987ae791'
data=[{
    'title':'first post',
    'content':'this is the content of the first post'
},{
    'title':'second post',
    'content':'this is the content of the second post'
}]
users=[]
@app.route("/")
def index():
    return render_template('home.html',posts=data)

@app.route("/home")
def home(data):
    return render_template('home.html',posts=data)
@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/contact")
def contact():
    return render_template('contact.html')
from templates.forms import RegisterForm
@app.route("/register",methods=['GET','POST'])
def register():
    form=RegisterForm()
    if form.validate_on_submit():
        flash(f"Account created for {form.username.data}",'success')
        users.append(form)
        return render_template('home.html',posts=users)
        # return redirect(url_for('home'))
    return render_template('register.html',title='register', form=form)