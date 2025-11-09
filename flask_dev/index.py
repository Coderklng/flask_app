from flask import Flask,render_template,request,jsonify,session,url_for,redirect
from flask.templating import _render
from flask_mysqldb import MySQL # pyright: ignore[reportMissingImports]
import bcrypt
from colorama import Fore,Back,Style
import pyfiglet
import requests

app = Flask(__name__)

app.secret_key = "mysql_db"
app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = ""
app.config["MYSQL_DB"] = "admin"

mysql = MySQL(app)


@app.route("/")
def home():
 return render_template("login.html")


@app.route("/home")
def page():
   return "<h1> Home Page </h1>"


@app.route("/about")
def pagerw():
   return "<h1> About Page </h1>"

@app.route("/contact")
def pagewear():
   return "<h1> Contact Page </h1>"

@app.route("/login")
def webpage():
   return render_template("login.html")

@app.route("/registeration",methods=['POST'])
def register():
   if request.method == "POST":
      email = request.form.get("email")
      password = request.form.get("password")
      if not email or not password:
         return "Please Fill All Fields"
      elif email == "admin" and password == "admin":
         return render_template("yureka.html")
      else:
         return render_template("login.html")
      

@app.route("/calculator")
def abacus():
   return render_template("calculator.html")


@app.route("/result",methods=['POST'])
def calculated_result():
   if request.method == "POST":
      num1 = int(request.form.get("num1"))
      num2 = int(request.form.get("num2"))
      print(num1)
      print(num2)
      operator = int(request.form.get("choice"))
      match operator:
         case 1:
           result = num1 + num2 
         case 2:
            result = num1 - num2
         case 3:
            result = num1 * num2
         case 4:
            result = num1 % num2
         case _:
            return jsonify({"message":"Invalid Choice"}),400
   return render_template("fuck.html",data=result)  


@app.route("/add")
def add_student():
 return render_template("signup.html")   


@app.route("/add_user",methods=['POST'])
def add_employee():
   if request.method == "POST":
      user = request.form.get("user")
      email = request.form.get("email")
      password = request.form.get("password")
      city = request.form.get("city")
      hashed_password = bcrypt.hashpw(password.encode('utf-8'),bcrypt.gensalt())
      if not user or not email or not password or not city:
         return "Please Fill all fields"
      
      session['name'] = user      
      cursor = mysql.connection.cursor()
      cursor.execute("insert into register(user,email,password,city) values(%s,%s,%s,%s)",(user,email,hashed_password,city))
      mysql.connection.commit()
      cursor.close()
   return render_template("yureka.html",session=session['name'])


@app.route("/select")
def get_data_db():
   cursor = mysql.connection.cursor()
   cursor.execute("select * from register")
   column = cursor.fetchall()
   return render_template("select.html",column=column)

@app.route("/login_user")
def dashboard_login():
   return render_template("parrot.html")

@app.route("/login_dashboard", methods=['POST'])
def signup_login_auth():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM register WHERE email = %s", (email,))
        column = cursor.fetchone()
        cursor.close()

        # ✅ check if user exists
        if column is None:
            return jsonify({"message": "❌ User not found"}), 404

        # ✅ password check (assuming 4th column is password)
         # Assuming password is stored in column index 3
        stored_hashed = column[3].encode('utf-8') if isinstance(column[3], str) else column[3]

        # ✅ Compare passwords
        if bcrypt.checkpw(password.encode('utf-8'), stored_hashed):
            session["user"] = email
            return render_template("yureka.html")
        else:
            return "❌ Incorrect password"

    # ✅ fallback for wrong method
    return jsonify({"message": "Invalid request method"}), 400


@app.route("/logout")
def logout_session():
   session['name'] = None
   return  render_template("signup.html")

@app.route("/update")
def update_route():
   id = request.args.get("id")
   cursor = mysql.connection.cursor()
   cursor.execute("select * from register where id = %s",(id,))
   row_select = cursor.fetchone()
   return render_template("update.html",row=row_select)

@app.route("/delete")
def delete_row():
  id = request.args.get("id")
  cursor = mysql.connection.cursor()
  cursor.execute("delete from register where id = %s",(id,))
  mysql.connection.commit()
  return redirect(url_for("get_data_db"))


@app.route("/api/ip")
def access_ip_finder():
  ip_finder = request.args.get("ip_search")
  print(Fore.BLUE,f"""{pyfiglet.figlet_format("*=I̷P̷ A̷D̷D̷R̷E̷S̷S̷ F̷I̷N̷D̷E̷R̷=*")}""",Fore.RED)
  response = requests.get(f"https://ipinfo.io/{ip_finder}/geo")
  fetchApi = response.json()
  print(fetchApi)
  return render_template("ip_finder.html",fetchApi=fetchApi),200


@app.errorhandler(404)
def page_not_found(e):
   return render_template("404.html"),404





if __name__ == "__main__":
    app.run(debug=True,host="0.0.0.0",port=5000)

    
