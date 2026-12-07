from flask import Flask
from flask import jsonify
from dotenv import dotenv_values
from flask import request
from flask import Response
from controllers import operation

app = Flask(__name__)


def get_port() -> int:
    config = dotenv_values(".env")
    if "PORT" in config:
        return int(str(config["PORT"]))
    return 5000


@app.route("/author")
def author() -> Response:
    author = {"name": "Artemiy Obraztsov", "course": 2, "age": 19}
    return jsonify(author)


@app.route("/sum")
def runner() -> Response:
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    return jsonify({"sum": operation(a, b)})  # type: ignore


@app.route("/")
def server_info() -> Response:
    return Response("My server")


if __name__ == "__main__":
    app.run(debug=True, port=get_port())
