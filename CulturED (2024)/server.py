from flask import Flask
from flask import render_template
from flask import request
import datetime


from flask import redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///posts.db'
db = SQLAlchemy(app)
modal_show = False
msg = ""

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Text, nullable=False)
    name = db.Column(db.Text, nullable=False)
    content = db.Column(db.Text, nullable=False)
    contact = db.Column(db.Text, nullable=False)



@app.route('/country')
def country():
  return render_template("visit.html")

@app.route('/cultivate')
def cultivate():
  return render_template("study.html")

@app.route('/cuisine')
def cuisine():
  return render_template("cuisine.html")

@app.route('/celebrate')
def celebrate():
  return render_template("celebrate.html")

@app.route('/')
def index():
  return render_template("index.html")
  
@app.route('/connect', methods=['GET', 'POST'])
def connect():
    global modal_show, msg
    if request.method == 'POST':
      if request.form['des'] == "post":
        if (request.form['name'] == "" or request.form['content'] == "" or request.form['contact'] == ""):
          return '', 204
        name = request.form['name']
        date = datetime.date.today().strftime("%m/%d/%Y")
        content = request.form['content']
        contact = request.form['contact']
        new_post = Post(name=name, content=content, contact=contact, date=date)
        db.session.add(new_post)
        db.session.commit()
        return redirect(url_for('connect') + "#post")
      elif request.form['des'] == "reply":
        p = Post.query.filter(Post.id == int(request.form['post'])).one_or_none()
        modal_show =True
        if p != None:
          nm = p.name
          ctc = p.contact
          db.session.delete(Post.query.filter(Post.id == int(request.form['post'])).one_or_none())
          db.session.commit()
          msg = "Thanks for helping out " + nm + "! Here is how they prefer to be contacted: " +ctc +"."
        else:
          msg = "Fortunately, someone has beat you to it and agreed to help this person out! Thanks for volunteering though!"
        return redirect(url_for('connect') + "#feed")
    posts = Post.query.all()
    try:
      return render_template('connect.html', posts=posts, msg=msg, modal_show=modal_show)
    finally: 
      modal_show = False
      msg = ""
if __name__ == '__main__':
  with app.app_context():
    db.create_all()  # Create the database tables if they don't exist
    app.run()
