from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Kasra Site</title>
        <style>
            body {
                background-color: #111;
                color: white;
                font-family: Arial;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
            }
            .box {
                text-align: center;
                background: #1f1f1f;
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 0 20px #00ffcc;
            }
            h1 {
                color: #00ffcc;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h1>سلام ابولی 😎🔥</h1>
            <p>این سایت با پایتون ساخته شده</p>
        </div>
    </body>
    </html>
    """)
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

