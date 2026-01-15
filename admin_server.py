from flask import Flask, request, jsonify
import pandas as pd

app = Flask(__name__)
EXCEL_FILE = "software_data.xlsx"

@app.route("/update-price", methods=["POST"])
def update_price():
    data = request.json
    index = data["index"]
    new_price = data["price"]

    df = pd.read_excel(EXCEL_FILE)
    df.at[index, "renewal_price"] = new_price
    df.to_excel(EXCEL_FILE, index=False)

    return jsonify({"message": "✅ Renewal price updated successfully"})

if __name__ == "__main__":
    app.run(debug=True)
