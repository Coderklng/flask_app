from flask import Flask,render_template,redirect,request,jsonify,send_from_directory,Response
from flask_mysqldb import MySQL # pyright: ignore[reportMissingImports]
import os 
from flask_cors import CORS 

app = Flask(__name__)

CORS(app)

app.secret = "login"
app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = ""
app.config["MYSQL_DB"] = "admin"
mysql = MySQL(app)

@app.route("/")
def index():
    return render_template("send_photo_db.html")


@app.route("/send_photo",methods=['GET','POST'])
def whatsapp():
    if request.method == "POST":
        file = request.files['file']
        video = request.files['video']
        audio = request.files['audio']
        upload_img = f"D:/flask_dev/static/uploads/{file.filename}"
        upload_video = f"D:/flask_dev/static/videos/{video.filename}"
        upload_audio = f"D:/flask_dev/static/audio/{audio.filename}"
        cursor = mysql.connection.cursor()
        cursor.execute("insert into phot_presentor(images,videos,audio) values(%s,%s,%s)",(upload_img,upload_video,upload_audio))
        mysql.connection.commit()
        cursor.close()
        file.save(f"static/uploads/{file.filename}")
        file.save(f"static/videos/{video.filename}")
        file.save(f"static/audio/{audio.filename}")
        return jsonify({"message":"Data Saved Succesfully"})

# @app.route("/get_images")
# def get_images():
#     cursor = mysql.connection.cursor()
#     cursor.execute("SELECT videos FROM phot_presentor")
#     data = cursor.fetchall()
#     cursor.close()
    
#     # Convert tuple list → simple list
#     path = [row[0] for row in data] 
#     print("Videos fetched:",path)  # Debugging
    
#     return render_template("show_img.html", path=path)

@app.route("/get_images")
def get_images():
    # List all files from static/videos folder
    video_folder = os.path.join(app.static_folder, "videos")
    videos = os.listdir(video_folder)   # ['demo.mp4', 'video1.mp4', ...]
    return render_template("show_img.html", path=videos)

# 📁 Route for serving video files
@app.route("/video/<filename>")
def video(filename):
    path = f"static/videos/{filename}"
    file_size = os.path.getsize(path)
    range_header = request.headers.get("Range", None)

    if range_header:
        start, end = range_header.replace("bytes=", "").split("-")
        start = int(start)
        end = int(end) if end else file_size - 1
        length = end - start + 1

        with open(path, "rb") as f:
            f.seek(start)
            data = f.read(length)

        rv = Response(data, status=206, mimetype="video/mp4")
        rv.headers.add("Content-Range", f"bytes {start}-{end}/{file_size}")
        rv.headers.add("Accept-Ranges", "bytes")
        return rv

    return Response(open(path, "rb"), mimetype="video/mp4")


@app.errorhandler(404)
def page_not_found(e):
  return render_template("404.html")


@app.route("/videos")
def video_fetch():
   cursor = mysql.connection.cursor()
   cursor.execute("SELECT videos FROM phot_presentor")
   fetchApiRequest = cursor.fetchall()
   return jsonify({"data":fetchApiRequest}),200



@app.route("/songs")
def songs_fetch():
   cursor = mysql.connection.cursor()
   cursor.execute("SELECT audio FROM phot_presentor")
   fetchApiRequest = cursor.fetchall()
   return jsonify({"data":fetchApiRequest}),200



if __name__ == "__main__":
    app.run(debug=True,host="0.0.0.0")
