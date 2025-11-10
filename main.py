from flask import Flask, render_template
import random
from logic import F1db
from deneme2 import run_simulation
app = Flask(__name__)

db = F1db()   
@app.route('/')
def index():
    return render_template('index.html')

app.run(debug=True)
