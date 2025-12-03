from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    display = ""

    if request.method == "POST":
        # ambil tampilan sebelumnya
        display = request.form.get("display", "")
        
        # tombol angka / operator
        if "btn" in request.form:
            display += request.form["btn"]

        # tombol clear
        if "clear" in request.form:
            display = ""

        # tombol sama dengan
        if "equal" in request.form:
            try:
                # ganti simbol agar Python bisa baca
                expression = display.replace("×", "*").replace("÷", "/")
                display = str(eval(expression))
            except:
                display = "Error"

    return render_template("index.html", display=display)

if __name__ == "__main__":
    app.run(debug=True)
