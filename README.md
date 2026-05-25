# TopPostExplorer

**Browse the top post from every subreddit in one place.**

![Demo](https://via.placeholder.com/600x400)

## Features
- Fetch the top post from every subreddit (configurable limit).
- Filter by time range (hour/day/week/month/year/all-time).
- Responsive grid layout with thumbnails.
- Mobile-friendly design.

## How It Works
1. Uses the [Reddit API (PRAW)](https://praw.readthedocs.io/) to fetch top posts.
2. Falls back to mock data if API credentials are missing.
3. Displays posts in a clean, filterable grid.

## Setup
### Prerequisites
- Python 3.8+
- Reddit API credentials (optional, for real data).

### Installation
```bash
git clone https://github.com/Femirins/TopPostExplorer.git
cd TopPostExplorer
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
```

### Configuration
Create a `.env` file in the project root:
```ini
REDDIT_CLIENT_ID=your_client_id
REDDIT_CLIENT_SECRET=your_client_secret
REDDIT_USER_AGENT=TopPostExplorer/1.0 by YourUsername
```

### Run
```bash
python app.py
```
Open [http://localhost:5000](http://localhost:5000) in your browser.

## Deployment
Deploy to any Flask-compatible host (e.g., Render, Railway, or Vercel with a Python adapter).

## License
MIT © Femirins## Note
This repository was published under "fairyfemirins" due to GitHub namespace restrictions. A transfer to "femirins" is pending.

To request a transfer, open an issue in this repository or contact [@femirins](https://github.com/femirins) on GitHub.

