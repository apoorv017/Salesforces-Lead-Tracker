from flask import Flask, render_template, request, redirect
from sf_client import get_leads, create_lead

app = Flask(__name__)

@app.route("/")
def home():
    leads = get_leads()
    return render_template("index.html", leads=leads)

@app.route("/add-lead", methods=["POST"])
def add_lead():
    last_name = request.form["last_name"]
    company = request.form["company"]
    email = request.form["email"]
    create_lead(last_name, company, email)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, port=5000)