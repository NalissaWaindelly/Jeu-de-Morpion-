# import pickle
# import numpy as np
# from flask import Flask, request, jsonify
# import pandas as pd
# import matplotlib.pyplot as plt
# from flask_cors import CORS
# import seaborn as sns
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# from sklearn.metrics import accuracy_score, f1_score, confusion_matrix

# # # Charger dataset
# # df = pd.read_csv("dataset.csv")

# # X = df.drop(columns=["x_wins", "is_draw"])
# # x_wins = df["x_wins"]
# # is_draw = df["is_draw"]

# # app = Flask(__name__)
# # CORS(app) 

# # # Charger modèle
# # model = pickle.load(open("model_xwins.pkl", "rb"))

# # @app.route("/predict", methods=["POST"])
# # def predict():
# #     data = request.json["board"]

# #     X = np.array(data).reshape(1, -1)
# #     proba = model.predict_proba(X)[0][1]

# #     return jsonify({"score": float(proba)})

# # app.run()

# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import pickle, numpy as np

# app = Flask(__name__)
# CORS(app, origins=["http://127.0.0.1:3000"])  # autorise toutes les requêtes cross-origin

# model = pickle.load(open("model_xwins.pkl", "rb"))

# @app.route("/predict", methods=["POST"])
# def predict():
#     data = request.json["board"]
#     X = np.array(data).reshape(1, -1)
#     proba = model.predict_proba(X)[0][1]
#     return jsonify({"score": float(proba)})

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
    response.headers.add('Access-Control-Allow-Methods', 'POST, OPTIONS')
    return response

model = pickle.load(open("model_xwins.pkl", "rb"))

@app.route("/predict", methods=["POST", "OPTIONS"])
def predict():
    if request.method == "OPTIONS":
        return jsonify({}), 200
    
    data = request.json["board"]
    X = np.array(data).reshape(1, -1)
    proba = model.predict_proba(X)[0][1]
    return jsonify({"score": float(proba)})

if __name__ == "__main__":
    app.run(debug=True, port=3000)