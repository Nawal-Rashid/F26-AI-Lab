
from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load('bestmodel.pkl')


@app.route('/', methods=['GET', 'POST'])
def home():

    prediction = None
    error = None

    if request.method == 'POST':

        try:
            pclass = int(request.form['Pclass'])
            sex = request.form['Sex']
            age = float(request.form['Age'])
            sibsp = int(request.form['SibSp'])
            parch = int(request.form['Parch'])
            fare = float(request.form['Fare'])
            embarked = request.form['Embarked']

            if pclass not in [1, 2, 3]:
                raise ValueError("Invalid passenger class.")

            if sex not in ['male', 'female']:
                raise ValueError("Invalid sex.")

            if age < 0 or sibsp < 0 or parch < 0 or fare < 0:
                raise ValueError("Values cannot be negative.")

            if embarked not in ['S', 'C', 'Q']:
                raise ValueError("Invalid embarkation port.")

            passenger = pd.DataFrame([{
                'Pclass': pclass,
                'Age': age,
                'SibSp': sibsp,
                'Parch': parch,
                'Fare': fare,
                'Sex': sex,
                'Embarked': embarked
            }])

            result = model.predict(passenger)[0]

            if result == 1:
                prediction = "Survived"
            else:
                prediction = "Did not survive"

        except (ValueError, KeyError):
            error = "Please enter valid values in all fields."

    return render_template(
        'index.html',
        prediction=prediction,
        error=error
    )


if __name__ == '__main__':
    app.run(debug=True, port=5001)
