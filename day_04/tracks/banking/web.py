from flask import Flask, render_template
from desktop import create_sample_bank

app = Flask(__name__)
bank = create_sample_bank()

@app.get("/")
def home():
    return "Welcome to Bank of America!"

@app.get("/accounts")
def accounts():
    return render_template("list.html", accounts=bank.items)

@app.route("/accounts/<number>")
def accounts_specific(number):
    return render_template("details.html", account=bank.find(number))

if __name__ == "__main__":
    app.run(debug=True)
