from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <html>
    <head><title>DZ-6</title></head>
    <body style="font-family:Arial;max-width:800px;margin:40px auto;padding:20px;">
        <h1>DZ-6 - Railway Deployment</h1>
        <p>This page is deployed on Railway.</p>
        <p>Student: Vladislav Makogon</p>
        <p>Course: Cloud Technologies (NaUKMA)</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
