import os
import threading
import webbrowser

from flask import Flask, render_template


def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")


reloader_child = os.environ.get("WERKZEUG_RUN_MAIN") == "true"
debug_mode = os.environ.get("FLASK_DEBUG") == "1"

if reloader_child or not debug_mode:
    threading.Timer(1.0, open_browser).start()

app = Flask(__name__)
app.config["TEMPLATES_AUTO_RELOAD"] = True

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/Research")
def research():
    return render_template("Research.html")

@app.route("/RealWorld")
def realworld():
    return render_template("RealWorld.html")

@app.route("/Reflection")
def reflection():
    return render_template("Reflection.html")

@app.route("/Bibliography")
def bibliography():
    return render_template("BibliographyV2.html")

@app.route("/StyleSheet")
def stylesheet():
    return render_template("StyleSheet.html")

@app.route("/Glossary")
def glossary():
    return render_template("Glossary.html")

if __name__ == "__main__":
    app.run(debug=True)
