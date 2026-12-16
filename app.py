from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)


@app.context_processor
def atuualizar_data():
    return
