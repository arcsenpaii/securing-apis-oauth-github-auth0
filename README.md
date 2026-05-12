# Securing APIs Using OAuth 2.0 with GitHub and Auth0

This laboratory project demonstrates GitHub OAuth login with Flask and protects API endpoints using the authenticated session.

## Objectives

- Explain the basic OAuth 2.0 flow.
- Implement login using GitHub OAuth.
- Protect `/profile` and `/api/secure-data`.
- Test unauthorized and authorized API access.

## GitHub OAuth Setup

Create a GitHub OAuth App:

- Homepage URL: `http://localhost:5000`
- Authorization callback URL: `http://localhost:5000/callback`

Then copy the Client ID and Client Secret.

## Local Setup

Install dependencies:

```powershell
pip install -r requirements.txt
```

Set your credentials:

```powershell
$env:GITHUB_CLIENT_ID="your-client-id"
$env:GITHUB_CLIENT_SECRET="your-client-secret"
$env:FLASK_SECRET_KEY="any-long-random-secret"
```

Run the app:

```powershell
python app.py
```

Open:

```text
http://localhost:5000
```


1. Login page before authentication.
2. GitHub authorization page.
3. Successful login at `/profile`.
4. Unauthorized access to `/profile` without login.
5. Logout result, then accessing `/profile` again.
6. Bonus: protected `/api/secure-data`.

## Critical Thinking Answers

1. When a user accesses `/profile` without logging in, the app returns `Unauthorized` with HTTP status code `401`.
2. After successful login, GitHub returns user profile data such as the GitHub ID, username, display name, avatar URL, and profile URL.
3. OAuth is more secure than traditional login because the application does not collect or store the user's GitHub password. GitHub authenticates the user and gives the app a limited access token.
4. Common challenges include configuring the callback URL exactly, protecting secrets, handling redirect errors, and checking whether the session exists before showing protected data.
5. This activity shows how third-party identity providers can authenticate users and how a web application can protect API routes based on login state.

## Auth0 Comparison

GitHub OAuth is useful when the application specifically wants GitHub identity. Auth0 is a broader identity platform that can connect to many providers, support enterprise login, customize login screens, and manage users centrally.
