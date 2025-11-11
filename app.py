from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Cloud PaaS using Render!"

if __name__ == "__main__":
    # Render expects your app to listen on 0.0.0.0 and use the PORT env variable
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
