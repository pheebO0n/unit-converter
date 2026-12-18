from flask import Flask, render_template, request
from converter import convert_length, convert_weight, convert_temperature

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        category = request.form.get("category")
        value_str = request.form.get("value", "").strip()
        from_unit = request.form.get("from_unit")
        to_unit = request.form.get("to_unit")

        # Validate numeric input
        try:
            value = float(value_str)
        except ValueError:
            error = "Please enter a valid number."
        else:
            try:
                if category == "length":
                    result = convert_length(value, from_unit, to_unit)
                elif category == "weight":
                    result = convert_weight(value, from_unit, to_unit)
                elif category == "temperature":
                    result = convert_temperature(value, from_unit, to_unit)
                else:
                    error = "Unknown conversion category."
            except ValueError as e:
                error = str(e)

    return render_template(
        "index.html",
        result=result,
        error=error,
        form_data=request.form if request.method == "POST" else {},
    )

if __name__ == "__main__":
    app.run(debug=True)
