# OtherSide (2025)

Social media feeds can easily become echo chambers: when you only follow people who share your views, the algorithm keeps showing you more of the same. OtherSide looks at the accounts you follow on Instagram, estimates the political lean of your feed, and temporarily follows accounts from the other side to balance it our. When you're done, it unfollows them so your account goes back to how it was. This helps diversify your views and explore other perspectives on current issues in order to bring you out of the echo chamber.

## Features

After you log in with your Instagram account, the dashboard lets you:

1. **Get followers**: fetch the list of accounts you follow.
2. **Trust index**: ask Gemini to rate the political trustworthiness of each large public account (10k+ followers) on a 1-10 scale.
3. **Diversify feed**: ask Gemini to classify your feed as conservative, moderate, or liberal and suggest public figures or news organizations from the opposite viewpoint.
4. **Follow / unfollow**: follow the suggested accounts, then remove them again when you're finished.

## Stack

- Flask for the backend
- instagrapi, an unofficial Instagram API client
- Google Gemini through the `google-genai` SDK
- Bootstrap 5 for styling
