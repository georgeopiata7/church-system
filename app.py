from flask import Flask, render_template, request, flash, session, url_for, redirect
from db import connect_db
from werkzeug.security import check_password_hash, generate_password_hash
import mysql.connector
import os
import uuid
from werkzeug.utils import secure_filename

app = Flask(__name__)
#Configure the secrete key
app.secret_key = "church_system_@2026"

@app.route('/')
def dashboard():
     return render_template("index.html")




@app.route('/login')
def login():
    return render_template('secretary_login.html')

@app.route('/secretary_login', methods = ['GET', 'POST'])
def secretary_login():
    #Takes user input and compare with credentials in database
        #Check if the form is submited
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        #convert the password into hash

        

        #Connect to database

        connection = connect_db()
        cursor = connection.cursor(dictionary=True)


        #retrieve  email from database and store in secretary
        cursor.execute("SELECT * FROM secretary_credentials WHERE username = %s AND email =%s",  (username, email))
        secretary = cursor.fetchone()

        #End connection from database
        cursor.close()
        connection.close()

        #Check if input matches credential in database

        if secretary:
            return render_template("add_announcement.html")

        else:
            return render_template("secretary_login.html", error= "Invalid Username or email!")

        


            
@app.route('/add_announcement', methods = ['GET', 'POST'])
def add_announcement():
     #Check if secretary submit the form
     if request.method == "POST":
          #Pull announcement inputs

          title = request.form["title"]
          message = request.form["message"]

          #connect to database
          #connect a bridge between our flask and database

          connection = connect_db()
          cursor = connection.cursor()

          #Insert secretary inputs into database
          cursor.execute(
               "INSERT  INTO announcements(title, message) VALUES(%s, %s)",(title, message)
          )
          #Save changes
          connection.commit()

          #Disconnecting with the database
          #Breaking the bridge between our flask and database

          cursor.close()
          connection.close()

          #What to return after announcement saved into the database
          return render_template("add_announcement.html")

          
     



@app.route('/view_announcement')
def view_announcement():
     #connect with database
     #create a bridge btwn our flask and database

     connection = connect_db()
     cursor = connection.cursor(dictionary=True)

     #Retrieve announcement from database
     cursor.execute(
          "SELECT * FROM announcements"
     )
     announcements = cursor.fetchall()

     #Break connection between flask and database
     
     cursor.close()
     connection.close()

     print("TYPE:", type(announcements))
     for item in announcements:
          print("ID:", item['id'])
          print("TITLE: ", item["title"])
          print("MESSAGE:", item["message"])



     if announcements is None:
          flash("Announcement Not found")

     #send announcement to html
     return render_template("view_announcement.html", announcements= announcements)
     



     #What to return
     return render_template("view_announcement.html")

@app.route('/events')
def events():

    return render_template("view_events.html")

@app.route('/path_to_add_event')
def path_to_add_event():
     return render_template("add_event.html")


@app.route('/add_event',  methods = ["GET", "POST"])
def add_event():
     #Check if pastor has submitted the form
     if request.method == "POST":

          #Pull event details to  flask
          event_title = request.form["event_title"]
          event_category = request.form["event_category"]
          event_date = request.form["event_date"]
          starting_time = request.form["starting_time"]
          ending_time = request.form["ending_time"]
          event_venue = request.form["event_venue"]
          event_description = request.form["event_description"]

          #Connect to the database
          #create a bridge btwn flask and database

          connection = connect_db()
          cursor = connection.cursor()

          #Insert event details into the database


     cursor.execute(
    """
    INSERT INTO events (
        event_title,
        event_category,
        event_date,
        starting_time,
        ending_time,
        event_venue,
        event_description
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """,
    (
        event_title,
        event_category,
        event_date,
        starting_time,
        ending_time,
        event_venue,
        event_description
    )
)


               

                
          
          #save changes

     connection.commit()

          #Terminate the connection btn flask and database
     cursor.close()
     connection.close()



          #What to return

     return render_template("add_event.html")
     

@app.route('/path_to_view_events')
def path_to_view_events():
     return render_template("view_events.html")


@app.route("/view_events")
def view_events():
     #Remove event from database and take it to view_event.html

     #Create connection to database
     #link flask to database

     connection = connect_db()
     cursor = connection.cursor(dictionary=True)

     #Retrieve events from database to flask

     cursor.execute(
          "SELECT * FROM events ORDER BY event_date ASC"
     )
     #Store retrieved events in a variable
     activities = cursor.fetchall()

     #Disconnect flask with database

     cursor.close()
     connection.close()

     #2 - take events to veiw_events.html(jinja templates)
     return render_template("view_events.html", activities =activities)





@app.route('/pastor_login')
def pastor_login():
    return render_template('pastor_login.html')

@app.route('/pastor_login_page', methods =['GET','POST'])
def pastor_login_page():

    #Check if the form is submitted

    if request.method == 'POST':
         #Get pastor credentials
         username = request.form['username']
         email = request.form['email']
         password = request.form['password']

         #Connect to database
         connection = connect_db()
         cursor = connection.cursor(dictionary=True)

         #Retrieve pastor credentials stored in database

         cursor.execute(
              "SELECT * FROM pastor_credentials WHERE username = %s AND email = %s", (username, email)
              
         )
         pastor = cursor.fetchone()

         #Check whether credentials match

         if pastor:
            
            return render_template('pastor.html')
             
         else:
              return "Invalid username, email, password"





            

    
@app.route('/view_leaders')
def view_leaders():
        #connect to database
         connection = connect_db()
         cursor = connection.cursor(dictionary=True)

        #Retrieval of leaders
         cursor.execute(
             "SELECT * FROM leaders"

        )
        #Stores leaders retrieve from database and save in variable
         leaders = cursor.fetchall()
         #Close database
         cursor.close()
         connection.close()

         return render_template('all_leaders.html' ,leaders = leaders)

@app.route('/path_to_add_new_member')
def path_to_add_new_member():
     return render_template("add_leader.html")


@app.route('/add_new_leader', methods = ['GET', 'POST' ])
def add_new_leader():

     #Check if pastor submit the form

     if request.method == 'POST':

          #Take user inputs
          full_name = request.form["full_name"]
          email = request.form["email"]
          phone = request.form["phone"]
          position = request.form["position"]
          department = request.form["department"]
          gender = request.form["gender"]

          #collect uploaded photograph
          photo = request.files.get("photo")

          #Check whether photo was collected

          if not photo or photo.filename == "":
               return "Please upload a leader's photograph"

          # Check allowed a formats
          allowed_extensions  = {"png", "jpg", "webp"}
          extension = photo.filename.rsplit(".", 1)[-1].lower()

          if "." not in photo.filename or extension not in allowed_extensions:
               return "Invalid image format"

          #Create a unique filename
          filename = secure_filename(photo.filename)
          unique_filename = f"{uuid.uuid4().hex}_{filename}"

          #create upload directory
          upload_folder = os.path.join(
               app.static_folder, "uploads", "leaders"
          )
          os.makedirs(upload_folder, exist_ok=True)

          #Save photography
          photo_path = os.path.join(upload_folder, unique_filename)
          photo.save(photo_path)





          #connect to database
          connection = connect_db()
          cursor = connection.cursor()

          #Insert into the database

          cursor.execute(
            """INSERT INTO leaders (full_name, email, phone, position, department, gender, photo) VALUES(%s, %s, %s, %s, %s, %s, %s)""", (full_name, email, phone, position, department, gender, unique_filename ))

          #Save changes
          connection.commit()

          #Close database
          cursor.close()
          connection.close()

          #Message to show leader was added successfully
          print("Leader was successfully added")

          #Return a response after saving
          return redirect(url_for('add_new_leader'))

           #Return the html page when opening the route
     return render_template("add_leader.html")

@app.route("/path_to_view_leaders")
def path_to_view_leaders():
     return render_template("all_leaders.html")

if __name__=='__main__':
    app.run(debug=True)