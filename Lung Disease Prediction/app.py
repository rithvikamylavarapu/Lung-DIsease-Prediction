from flask import Flask, render_template, request
import pickle
import numpy as np
app = Flask(__name__)
model = pickle.load(open('lung_disease_model.plk', 'rb'))
@app.route('/')
def home():
 return render_template('home.html')
@app.route('/predict', methods=['POST'])
def predict():
    d1 = (request.form['smoke'])
    d2 = float(request.form['fvc'])
    d3 = float(request.form['fec1'])
    d4 = (request.form['pefr'])
    d5 = (request.form['o2'])
    d6 = (request.form['abgO2'])
    d7 = (request.form['abgCO2'])
    d8 = (request.form['abgPH'])
    d9 = (request.form['asthma'])
    d10 = (request.form['otherDiseases'])
    d11 = float(request.form['age'])
    arr=[d1,d4,d5,d6,d7,d8,d9,d10]
    arr=[d1,d4,d5,d6,d7,d8,d9,d10]
    if d1=="Yes":
        d1=1
    elif d1=="No":
        d1=0
    if d4=="Yes":
        d4=1
    elif d4=="No":
        d4=0
    if d5=="Yes":
        d5=1
    elif d5=="No":
        d5=0
    if d6=="Yes":
        d6=1
    elif d6=="No":
        d6=0
    if d7=="Yes":
        d7=1
    elif d7=="No":
        d7=0
    if d8=="Acidic":
        d8=1
    elif d8=="Basic":
        d8=0
    if d9=="Yes":
        d9=1
    elif d9=="No":
        d9=0
    if d10=="Yes":
        d10=1
    elif d10=="No":
        d10=0
    arr = np.array([[d1, d2, d3,d4,d5,d6,d7,d8,d9,d10,d11]])
    pred = model.predict(arr)
    return render_template('After.html', data=pred[0])

if __name__ == "__main__":
 app.run(debug=True)