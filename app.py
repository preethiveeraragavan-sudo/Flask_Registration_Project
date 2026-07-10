from flask import Flask,render_template,request
import mysql.connector

app = Flask(__name__)
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="flask_project"
)

cursor = db.cursor()

print("Database connected successfully")

@app.route('/')    
def home():
    return render_template('home.html')

@app.route('/contact', methods=['GET','POST'])
def contact():

    if request.method == 'POST':
       
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message = request.form.get('message')

        return render_template('success.html',
                               name=name,
                               email=email,
                               phone=phone,
                               message=message)

    return render_template('contact.html')

@app.route('/register',methods=['GET','POST'])
def register_page():
   
    if request.method == 'POST':

        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        message = request.form.get('message')

        sql = "INSERT INTO `user` (name,email,password,message) Values(%s,%s,%s,%s)"

        values = (name,email,password,message)

        cursor.execute(sql,values)

        db.commit()

        return render_template('success.html',
                           name=name,
                           email=email,
                           message=message)

    return render_template('register.html')

if __name__ =="__main__":
   app.run(debug=True)