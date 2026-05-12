import os

from authlib.integrations.flask_client import OAuth
from flask import Flask, jsonify, redirect, render_template_string, session, url_for


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key-change-me")

oauth = OAuth(app)

github = oauth.register(
    name="github",
    client_id=os.environ.get("GITHUB_CLIENT_ID"),
    client_secret=os.environ.get("GITHUB_CLIENT_SECRET"),
    access_token_url="https://github.com/login/oauth/access_token",
    authorize_url="https://github.com/login/oauth/authorize",
    api_base_url="https://api.github.com/",
    client_kwargs={"scope": "read:user user:email"},
)


PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>OAuth 2.0 GitHub Login</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      max-width: 720px;
      margin: 48px auto;
      padding: 0 20px;
      line-height: 1.5;
      color: #24292f;
    }
    a, button {
      display: inline-block;
      background: #0969da;
      color: white;
      padding: 10px 14px;
      border-radius: 6px;
      text-decoration: none;
      border: 0;
      font-size: 16px;
    }
    pre {
      background: #f6f8fa;
      border: 1px solid #d0d7de;
      padding: 14px;
      overflow: auto;
    }
  </style>
</head>
<body>
  {{ body|safe }}
</body>
</html>
"""


@app.route("/")
def home():
    if "user" in session:
        return redirect(url_for("profile"))

    return render_template_string(
        PAGE,
        body="""
        <h1>GitHub OAuth Login</h1>
        <p>This application uses OAuth 2.0 to sign in with GitHub before allowing access to protected API data.</p>
        <a href="/login">Login with GitHub</a>
        """,
    )


@app.route("/login")
def login():
    if not github.client_id or not github.client_secret:
        return (
            "OAuth configuration is missing. Set GITHUB_CLIENT_ID and "
            "GITHUB_CLIENT_SECRET, then restart Flask.",
            500,
        )

    redirect_uri = os.environ.get(
        "OAUTH_REDIRECT_URI",
        f"http://localhost:{os.environ.get('PORT', 5000)}/callback",
    )
    return github.authorize_redirect(redirect_uri)


@app.route("/callback")
def callback():
    token = github.authorize_access_token()
    user_response = github.get("user", token=token)
    user = user_response.json()

    session["user"] = {
        "id": user.get("id"),
        "login": user.get("login"),
        "name": user.get("name"),
        "avatar_url": user.get("avatar_url"),
        "html_url": user.get("html_url"),
    }
    return redirect(url_for("profile"))


@app.route("/profile")
def profile():
    if "user" not in session:
        return "Unauthorized", 401

    return render_template_string(
        PAGE,
        body=f"""
        <h1>Profile</h1>
        <p>You are authenticated with GitHub.</p>
        <pre>{session["user"]}</pre>
        <p>
          <a href="/api/secure-data">View secure API data</a>
          <a href="/logout">Logout</a>
        </p>
        """,
    )


@app.route("/api/secure-data")
def secure_data():
    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify(
        {
            "message": "This protected API data is visible only after login.",
            "user": session["user"],
        }
    )


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, port=port)
