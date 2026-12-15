import os
import threading
import webbrowser

from flask import Flask, render_template

app = Flask(__name__)
app.config["TEMPLATES_AUTO_RELOAD"] = True


def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/Research.html")
def research():
    return render_template("Research.html")


@app.route("/RealWorld.html")
def realworld():
    return render_template("RealWorld.html")


@app.route("/Reflection.html")
def reflection():
    return render_template("Reflection.html")


@app.route("/Bibliography.html")
def bibliography():
    return render_template("BibliographyV2.html")


@app.route("/StyleSheet.html")
def stylesheet():
    return render_template("StyleSheet.html")


@app.route("/Glossary.html")
def glossary():
    return render_template("Glossary.html")


if __name__ == "__main__":
    reloader_child = os.environ.get("WERKZEUG_RUN_MAIN") == "true"
    debug_mode = os.environ.get("FLASK_DEBUG") == "1"

    if reloader_child or not debug_mode:
        threading.Timer(1.0, open_browser).start()

    app.run(debug=True)