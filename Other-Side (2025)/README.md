# OtherSide (2025)

Social media feeds can easily become echo chambers: when you only follow people who share your views, the algorithm keeps showing you more of the same. OtherSide looks at the accounts you follow on Instagram, estimates the political lean of your feed, and temporarily follows accounts from the other side to balance it. When you're done, it unfollows them so your account goes back to how it was.

## Features

After you log in with your Instagram account, the dashboard lets you:

1. **Get followers**: fetch the list of accounts you follow.
2. **Trust index**: ask Gemini to rate the political trustworthiness of each large public account (10k+ followers) on a 1–10 scale.
3. **Diversify feed**: ask Gemini to classify your feed as conservative, moderate, or liberal and suggest public figures or news organizations from the opposite viewpoint.
4. **Follow / unfollow**: follow the suggested accounts, then remove them again when you're finished.

## Stack

- Flask
- [instagrapi](https://github.com/subzeroid/instagrapi), an unofficial Instagram API client
- Google Gemini (`gemini-2.5-flash`) through the `google-genai` SDK
- Bootstrap 5

## Running

```bash
pip install flask instagrapi google-genai
export GEMINI_API_KEY="your-key-here"   # Windows PowerShell: $env:GEMINI_API_KEY="your-key-here"
python flask_app.py
```

Then open http://127.0.0.1:5000 and go to **Try it Out!**

## Notes

- The app writes `session_<username>.json` (Instagram session) and `<username>.json` (cached follower data) to the working directory. These files are gitignored and should never be committed.
- instagrapi uses Instagram's private API, so Instagram may challenge or rate-limit logins. Use a test account.
- The app keeps a single global login, so it is meant for local, single-user demos only.
