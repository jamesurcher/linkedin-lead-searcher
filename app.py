import rule
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from profile_summary import profile_summary_with

load_dotenv()

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route ("/process", methods=["POST"])
def process():
    name = request.form["name"]
    summary, profile_pic_url = profile_summary_with(name=name)
    print("API RETURN:", summary.to_dict(), profile_pic_url)
    return jsonify(
        {
            "summary_and_facts": summary.to_dict(),
            "photoUrl": profile_pic_url
        }
    )

if __name__ == '__main__':

    app.run(host='0.0.0', port=5001, debug=True)
