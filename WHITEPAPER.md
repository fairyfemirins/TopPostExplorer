# TopPostExplorer: Technical White Paper

## Problem Statement
Reddit’s default "Top" page prioritizes posts from large subreddits, drowning out niche communities. Users lack a tool to discover the **single top post** from every subreddit.

## Solution
**TopPostExplorer** is a Flask web app that:
1. Fetches the top post from every subreddit (or a user-defined list) via the Reddit API (PRAW).
2. Displays results in a responsive Bootstrap grid.
3. Requires no database; uses in-memory caching for performance.

## Architecture
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Reddit    │    │   Flask     │    │   Browser   │
│   API       │───▶│   Backend   │───▶│   Frontend  │
└─────────────┘    └─────────────┘    └─────────────┘
```

## Deployment
1. Clone the repository.
2. Set up `.env` with Reddit API credentials.
3. Run `python3 app.py`.
4. Access at `http://localhost:5000`.

## License
MIT