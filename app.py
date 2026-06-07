from flask import Flask
import subprocess
import platform

app = Flask(__name__)

@app.route("/")
def home():
    who = subprocess.run(["whoami"], capture_output=True, text=True).stdout.strip()
    sys = platform.system()
    kernel = platform.release()

    return f"""
    <pre>
    ==========================
      gececi-rce-poc
    ==========================

    user: {who}
    system: {sys}
    kernel: {kernel}

    status: ok
    </pre>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
