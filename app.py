from flask import Flask, render_template, request
import socket

app = Flask(__name__)

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((host, port))

        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown"

            sock.close()

            return {
                "port": port,
                "service": service,
                "status": "Open"
            }

        sock.close()

    except:
        pass

    return None


@app.route("/", methods=["GET", "POST"])
def index():

    results = []

    if request.method == "POST":

        host = request.form["host"]
        start = int(request.form["start"])
        end = int(request.form["end"])

        for port in range(start, end + 1):

            result = scan_port(host, port)

            if result:
                results.append(result)

    return render_template(
        "index.html",
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)