from flask import Flask, render_template, request

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Dashboard
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# Crop Recommendation
@app.route('/crop', methods=['GET', 'POST'])
def crop():
    recommendation = ""
    if request.method == 'POST':
        season = request.form.get('season')
        soil = request.form.get('soil')

        if season == "Monsoon" and soil == "Loamy":
            recommendation = "Rice"
        elif season == "Summer" and soil == "Sandy":
            recommendation = "Groundnut"
        elif season == "Winter" and soil == "Clay":
            recommendation = "Wheat"
        else:
            recommendation = "Banana"

    return render_template("crop.html", recommendation=recommendation)

# Disease Detection
@app.route('/disease', methods=['GET', 'POST'])
def disease():
    result = ""
    if request.method == 'POST':
        disease = request.form.get('disease')

        if disease == "Leaf Spot":
            result = "Use Copper Fungicide."
        elif disease == "Powdery Mildew":
            result = "Spray Sulphur Fungicide."
        elif disease == "Bacterial Wilt":
            result = "Improve drainage and use disease-free seedlings."
        else:
            result = "Healthy Plant."

    return render_template("disease.html", result=result)

# Weather Page
@app.route('/weather')
def weather():
    weather = {
        "temperature": "30°C",
        "humidity": "78%",
        "rainfall": "40%",
        "condition": "Partly Cloudy"
    }
    return render_template("weather.html", weather=weather)

# AI Chatbot
@app.route('/chatbot', methods=['GET', 'POST'])
def chatbot():
    if request.method == 'POST':
        question = request.form.get('question')

        answer = "Sorry, I don't understand."

        if "rice" in question.lower():
            answer = "Rice grows best in loamy soil with sufficient water."

        elif "fertilizer" in question.lower():
            answer = "Use NPK fertilizer according to the crop requirement."

        elif "water" in question.lower():
            answer = "Irrigate early in the morning or evening."

        elif "banana" in question.lower():
            answer = "Banana requires warm weather and well-drained soil."

        return render_template("chatbot_result.html",
                               question=question,
                               answer=answer)

    return render_template("chatbot.html")


if __name__ == "__main__":
    app.run(debug=True)