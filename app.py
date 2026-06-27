from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Model Load કરો
model = joblib.load("model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    failed_logins = int(request.form["failed_logins"])
    traffic = int(request.form["traffic"])
    malware_detected = int(request.form["malware_detected"])

    prediction = model.predict([[failed_logins, traffic, malware_detected]])

    if prediction[0] == 1:
        result = "⚠ Threat Detected!"
    else:
        result = "✅ Safe Traffic"

    return render_template("index.html", prediction=result)

if __name__ == "__main__":
    app.run(debug=True)