from flask import Flask, render_template, request

def with_2_g_2_n(x1, x2, y1, y2, z1, z2, r1, r2, n, n2):
    
    a = [x1, y1, z1, r1]
    b = [x2, y2, z2, r2]

    r = [i*n for i in a]

    p = [i*n2 for i in b]


    l = [r[i]+p[i] for i in range(len(a))]


    return l


app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
@app.route("/index", methods=["GET", "POST"])
def index():
        if request.method == "POST":
            x1 = request.form["x1"]
            y1 = request.form["y1"]
            z1 = request.form["z1"]

            n1, n2 = request.form["n1"], request.form["n2"]

            x2 = request.form["x2"]
            y2 = request.form["y2"]
            z2 = request.form["z2"]

            r1 = request.form["r1"]
            r2 = request.form["r2"]

            l = with_2_g_2_n(int(x1), int(x2), int(y1), int(y2), int(z1), int(z2), int(r1), int(r2), int(n1), int(n2))


            return render_template("index.html", output1=l)
        else:
            return render_template("index.html", output1="")