from flask import Flask, render_template, request, redirect

app = Flask (__name__)

app.secret_key = 'my_secret_key'

users = {
    'Emilia':'00000',
    'Fortune':'00001',
    'Overcomer':'00002',
    'Gabriel':'00003',
    'Ekemini':'00004',
    'MRUWEM':'00005',
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    message=""
    if request.method == 'POST':
        name = request.form['username']
        email = request.form['password']
        address = request.form['address']
        print (name, email, address)
        if "@" not in email:
            message = "Invalid Email, Please include '@' "
        else:
            message = f"Thanks {name}, we received your details"
    return render_template("contact.html", message=message)

    
@app.route("/gallery")
def gallery():
    images = ["pic1.jpg", "pic2.jpg", "pic3.jpg", "pic4.jpg", "pic5.jpg", "pic6.jpg", "pic7.jpg", "pic8.jpg", "pic9.jpg"]    
    return render_template("gallery.html", images=images) 

@app.route("/image1")
def image1():
    message = "Image FULL VIEW"
    return render_template("image1.html", message=message)

if __name__ == '__main__':
    app.run()