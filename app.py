from flask import Flask,render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')
def home():
    df = pd.read_csv("crypto_data.csv")
    data = df.to_dict(orient="records")
    print(data)
    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)