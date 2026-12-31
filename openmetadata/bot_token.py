"""Print the ingestion bot token. The first run also replaces the default admin password."""

import base64
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

HOST = os.environ["OMD_HOST"].rstrip("/") + "/v1"
EMAIL = "admin@open-metadata.org"


def call(method, path, body=None, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(HOST + path, data, headers, method=method)  # noqa: S310
    with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310
        text = response.read().decode()
    # changePassword answers with a plain sentence.
    return json.loads(text) if text.startswith("{") else text


def login(password):
    body = {"email": EMAIL, "password": base64.b64encode(password.encode()).decode()}
    return call("POST", "/users/login", body)["accessToken"]


def admin_token():
    password = Path(".local/secrets/omd_admin").read_text()
    try:
        return login(password)
    except urllib.error.HTTPError as error:
        if error.code not in (400, 401):
            raise
    default = "admin"
    change = {
        "username": "admin",
        "requestType": "SELF",
        "oldPassword": default,
        "newPassword": password,
        "confirmPassword": password,
    }
    call("PUT", "/users/changePassword", change, login(default))
    return login(password)


def main():
    token = admin_token()
    bot = call("GET", "/bots/name/ingestion-bot", token=token)
    mechanism = call("GET", f"/users/auth-mechanism/{bot['botUser']['id']}", token=token)
    print(mechanism["config"]["JWTToken"])


if __name__ == "__main__":
    main()
