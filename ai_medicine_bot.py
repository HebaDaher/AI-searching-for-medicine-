# ai_medicine_bot.py

from pyswip import Prolog
from flask import Flask, request, jsonify, render_template
import os
import random
import re

app = Flask(__name__)
prolog = Prolog()
prolog.consult(os.path.join(os.path.dirname(os.path.abspath(__file__)), "med_knowledge.pl"))

# Symptoms become Prolog atoms, so only allow simple words (letters, digits, "_").
# "Sore throat" -> sore_throat. Anything else is rejected instead of being pasted
# into the Prolog query (which would let a user run arbitrary Prolog).
SYMPTOM_RE = re.compile(r"^[a-z][a-z0-9_]{0,40}$")

def to_atom(text):
    atom = re.sub(r"[\s-]+", "_", text.strip().lower())
    return atom if SYMPTOM_RE.match(atom) else None

# Mock function to simulate buying medicine
def buy_medicine_online(medicine):
    stores = ['Amazon', 'HealthKart', 'LocalPharma']
    return {
        'medicine': medicine,
        'price': f"${random.randint(5, 20)}",
        'store': random.choice(stores),
        'link': f"https://lifepharmacy.com/search?q={medicine}"
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    symptom = to_atom(request.form.get('symptom', ''))
    if symptom is None:
        return jsonify({'message': 'Please enter one symptom, e.g. fever or sore throat'}), 400
    results = list(prolog.query(f"recommend_medicine({symptom}, Medicine)"))
    if not results:
        return jsonify({'message': 'No medicine found'}), 404

    recommendations = []
    for res in results:
        med = res["Medicine"]
        purchase = buy_medicine_online(med)
        recommendations.append(purchase)

    return jsonify(recommendations)

if __name__ == "__main__":
    # Debug mode only when asked for: FLASK_DEBUG=1 python3 ai_medicine_bot.py
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1", port=5050)
