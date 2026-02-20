from flask import Flask, render_template, request
from pymongo import MongoClient
import os


client = MongoClient(os.environ.get("MONGO_URI"))

app = Flask(__name__)

# HOME PAGE
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/category')
def category():
    return render_template('category.html')


# CHECK RISK PAGE
@app.route('/check')
def check():
    return render_template('check.html')

@app.route('/heart')
def heart():
    return render_template('heart.html')


@app.route('/heart-result', methods=['POST'])
def heart_result():
    name = request.form['name']
    age = int(request.form['age'])
    bmi = float(request.form['bmi'])
    bp = int(request.form['bp'])
    cholesterol = int(request.form['cholesterol'])
    chest_pain = request.form['chest_pain']
    heart_rate = int(request.form['heart_rate'])
    smoking = request.form['smoking']
    activity = request.form['activity']

    risk_score = 0

    if age > 45: risk_score += 1
    if bmi > 30: risk_score += 1
    if bp > 140: risk_score += 1
    if cholesterol > 200: risk_score += 1
    if chest_pain == "yes": risk_score += 2
    if smoking == "yes": risk_score += 1
    if activity == "low": risk_score += 1

    if risk_score >= 6:
        risk = "High Risk"
        advice = "Avoid oily food, reduce salt, exercise regularly, and consult a cardiologist."
    elif risk_score >= 3:
        risk = "Moderate Risk"
        advice = "Improve diet, walk daily, and monitor blood pressure."
    else:
        risk = "Low Risk"
        advice = "Maintain a healthy lifestyle and regular exercise."

    return render_template(
        "result.html",
         name=name,
         risk=risk,
         advice=advice,
         diet="Low salt, fruits, whole grains, avoid fried food.",
         risk_score=risk_score,
         max_score=8,
         organ="Heart",
         chart_color = "#ff4d4d"
    )



@app.route('/lungs')
def lungs():
    return render_template('lungs.html')


@app.route('/lungs-result', methods=['POST'])
def lungs_result():
    name = request.form['name']
    age = int(request.form['age'])
    bmi = float(request.form['bmi'])
    smoking = request.form['smoking']
    breathlessness = request.form['breathlessness']
    cough = request.form['cough']

    risk_score = 0
    if smoking == "yes": risk_score += 2
    if breathlessness == "yes": risk_score += 2
    if cough == "yes": risk_score += 1
    if bmi > 30: risk_score += 1

    if risk_score >= 4:
        risk = "High Risk"
        advice = "Avoid smoking, increase lung exercises, avoid pollution, consult pulmonologist."
        diet = "Eat antioxidant-rich foods: fruits, green vegetables."
    elif risk_score >= 2:
        risk = "Moderate Risk"
        advice = "Reduce exposure to smoke, practice breathing exercises."
        diet = "Warm fluids, ginger, turmeric milk."
    else:
        risk = "Low Risk"
        advice = "Maintain healthy lungs with exercise."
        diet = "Balanced diet, hydration."

    return render_template("result.html", name=name, risk=risk, advice=advice, diet=diet , chart_color="#66cc99")

@app.route('/brain')
def brain():
    return render_template('brain.html')


@app.route('/brain-result', methods=['POST'])
def brain_result():
    name = request.form['name']
    age = int(request.form['age'])
    headache = request.form['headache']
    memory = request.form['memory']

    risk_score = 0
    if age > 50: risk_score += 1
    if headache == "yes": risk_score += 2
    if memory == "yes": risk_score += 2

    if risk_score >= 4:
        risk = "High Risk"
        advice = "Reduce stress, improve sleep, consult neurologist."
        diet = "Omega-3 foods, walnuts, berries."
    elif risk_score >= 2:
        risk = "Moderate Risk"
        advice = "Mental exercises, meditation."
        diet = "Healthy fats, hydration."
    else:
        risk = "Low Risk"
        advice = "Maintain mental fitness."
        diet = "Balanced diet."

    return render_template("result.html", name=name, risk=risk, advice=advice, diet=diet ,  chart_color="#b366ff")

@app.route('/blood')
def blood():
    return render_template('blood.html')


@app.route('/blood-result', methods=['POST'])
def blood_result():
    name = request.form['name']
    age = int(request.form['age'])
    diabetes = request.form['diabetes']
    swelling = request.form['swelling']

    risk_score = 0
    if diabetes == "yes": risk_score += 2
    if swelling == "yes": risk_score += 2
    if age > 50: risk_score += 1

    if risk_score >= 4:
        risk = "High Risk"
        advice = "Monitor blood circulation, consult physician."
        diet = "Low sugar, leafy greens, hydration."
    elif risk_score >= 2:
        risk = "Moderate Risk"
        advice = "Regular walking, reduce sugar."
        diet = "Fiber-rich foods."
    else:
        risk = "Low Risk"
        advice = "Maintain circulation."
        diet = "Healthy balanced meals."

    return render_template("result.html", name=name, risk=risk, advice=advice, diet=diet, chart_color="#ff9966")

# RESULT PAGE (LOGIC HAPPENS HERE)
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    age = int(data['age'])
    bp = int(data['bp'])
    sugar = int(data['sugar'])
    bmi = float(data['bmi'])
    heart_rate = int(data['heart_rate'])
    smoking = data['smoking']
    activity = data['activity']
    family_history = data['family_history']

    risk_score = 0

    if age > 45:
        risk_score += 1
    if bp > 140:
        risk_score += 1
    if sugar > 160:
        risk_score += 1
    if bmi > 30:
        risk_score += 1
    if heart_rate > 100:
        risk_score += 1
    if smoking == "yes":
        risk_score += 1
    if activity == "low":
        risk_score += 1
    if family_history == "yes":
        risk_score += 1

    if risk_score >= 6:
        risk = "High Risk"
        advice = "Immediate medical consultation is advised."
    elif risk_score >= 3:
        risk = "Moderate Risk"
        advice = "Adopt healthier habits and monitor your health."
    else:
        risk = "Low Risk"
        advice = "You are currently healthy. Maintain a balanced lifestyle."

    return render_template("result.html", risk=risk, advice=advice)

@app.route('/kidney')
def kidney():
    return render_template('kidney.html')


@app.route('/kidney-result', methods=['POST'])
def kidney_result():
    name = request.form['name']
    age = int(request.form['age'])
    bmi = float(request.form['bmi'])
    bp = int(request.form['bp'])
    diabetes = request.form['diabetes']
    creatinine = float(request.form['creatinine'])
    urine_issue = request.form['urine_issue']
    smoking = request.form['smoking']
    activity = request.form['activity']

    risk_score = 0

    if age > 45: risk_score += 1
    if bmi > 30: risk_score += 1
    if bp > 140: risk_score += 1
    if diabetes == "yes": risk_score += 2
    if creatinine > 1.3: risk_score += 2
    if urine_issue == "yes": risk_score += 1
    if smoking == "yes": risk_score += 1

    if risk_score >= 6:
        risk = "High Risk"
        advice = (
            "Reduce salt and protein intake, drink adequate water, "
            "avoid painkillers, and consult a nephrologist."
        )
    elif risk_score >= 3:
        risk = "Moderate Risk"
        advice = (
            "Monitor blood pressure, stay hydrated, reduce processed foods, "
            "and schedule regular kidney checkups."
        )
    else:
        risk = "Low Risk"
        advice = (
            "Maintain hydration, balanced diet, and healthy lifestyle."
        )

    return render_template(
        "result.html",
         name=name,
         risk=risk,
         advice=advice,
         diet="Low salt diet, adequate water, avoid excess protein.",
         risk_score=risk_score,
         max_score=8,
         organ="Kidney",
         chart_color="#4da6ff"
    )


# ABOUT PAGE
@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == '__main__':
    app.run(debug=True)