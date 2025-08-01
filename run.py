from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy



app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
db = SQLAlchemy(app)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(30), nullable=False)
    number = db.Column(db.String(15), nullable=False)
    email = db.Column(db.String(20), nullable=True)

    def __repr__(self):
        return f"<Contact {self.id}>"
    
with app.app_context():
    db.create_all()



@app.route('/')
def index():
    contacts = Contact.query.all()
    return render_template('index.html', contacts = contacts)

#path for the create new
@app.route('/add', methods=['POST', 'GET'])
def add():
    if request.method == 'POST':
        name = request.form.get('name')
        number = request.form.get('number')
        email = request.form.get('email')
        contact = Contact(name=name, number=number, email=email)
        db.session.add(contact)
        db.session.commit()
        return redirect('/')
    return render_template('add.html')

@app.route('/delete/<int:id>')
def delete(id:int):
    contact = Contact.query.get_or_404(id)
    if contact:
        db.session.delete(contact)
        db.session.commit()
    return redirect('/')

@app.route('/edit/<int:id>', methods=['POST', 'GET'])
def edit(id:int):
    contact = Contact.query.get_or_404(id)
    if request.method == 'POST':
        name = request.form.get('name')
        number = request.form.get('number')
        email = request.form.get('email')
        contact.name = name
        contact.number = number
        contact.email = email
        db.session.commit()
        return redirect('/')
    return render_template('edit.html', contact=contact)


@app.route('/contact/<int:id>')
def go(id:int):
    contact = Contact.query.get_or_404(id)
    if contact:
        return render_template('view.html', contact=contact)
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)