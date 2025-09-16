# b.py

from wtforms import Form , StringField, EmailField , validators

class UserForm(Form) : 
    username = StringField('Thanhbo' , [validators.length(min = 4 , max = 25)])
  