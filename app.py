from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Hola DevOps</title>
    <style>
        body {
            background-color: #3A5F3A; /* Verde militar */
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            text-align: center;
        }
        h1 {
            color: #FFFFFF; /* Blanco */
            font-size: 70px;
            font-family: Arial, Helvetica, sans-serif;
            margin-bottom: 20px;
        }
        p {
            color: #FFFFFF; /* Blanco */
            font-size: 28px;
            font-family: Arial, Helvetica, sans-serif;
            margin: 0;
        }
    </style>
</head>
<body>
    <div>
        <h1>Hola Mundo DevOps 🚀</h1>
        <p>(GABRIEL ARIAS 2023-0918)</p>
    </div>
</body>
</html>
"""

@app.route("/")
def hello():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
