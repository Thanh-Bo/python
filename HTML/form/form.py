from flask import Flask , render_template , request
from b import UserForm
app = Flask(__name__) 
@app.route('/')
def index() : 
    return render_template('login.html')

@app.route('/submit' , methods = ['POST'])
def submit()  : 
    form = UserForm(request.form)
    if form.validate() : 
        username = request.form['username']
        email = request.form['email']
        return f'Hello {username} ! Your email is {email}.'
    else : 
        return "Invalid form"

if __name__ == "__main__" :
    app.run()