from flask import Flask, render_template, request
from utils.translator import PaliTranslator

app = Flask(__name__)
translator = PaliTranslator("data/pali_dictionary.json")

@app.route("/", methods=["GET", "POST"])
def index():
    translation = ""
    if request.method == "POST":
        input_text = request.form.get("pali_text", "")
        translation = translator.translate_sentence(input_text)
    return render_template("index.html", translation=translation)

if __name__ == "__main__":
    app.run(debug=True)
