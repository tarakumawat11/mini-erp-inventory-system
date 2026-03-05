from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Mini ERP Inventory Management System Running Successfully!"

if __name__ == '__main__':
    app.run(debug=True)