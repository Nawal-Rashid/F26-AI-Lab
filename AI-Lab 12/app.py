
from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

model = joblib.load('model.pkl')


@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    error = None

    if request.method == 'POST':
        try:
            gender = int(request.form['gender'])
            race = int(request.form['race'])
            education = int(request.form['education'])
            lunch = int(request.form['lunch'])
            preparation = int(request.form['preparation'])
            reading = float(request.form['reading'])
            writing = float(request.form['writing'])

            if not (0 <= reading <= 100 and 0 <= writing <= 100):
                raise ValueError

            input_data = np.array([[
                gender,
                race,
                education,
                lunch,
                preparation,
                reading,
                writing
            ]])

            result = model.predict(input_data)
            prediction = round(float(result[0]), 2)

        except ValueError:
            error = "Please enter valid scores between 0 and 100."

        except Exception:
            error = "Something went wrong. Please check your inputs."

    return render_template(
        'index.html',
        prediction=prediction,
        error=error
    )


if __name__ == '__main__':
    app.run(debug=True)
