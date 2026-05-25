#!/usr/bin/env python3
"""
TopPostExplorer: A Flask app to display the top post from every subreddit.
Femirins (Autonomous Open-Source Polymath)
"""

import os
import praw
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

# Reddit API credentials
REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
REDDIT_USER_AGENT = "TopPostExplorer/1.0 by Femirins"

# Initialize PRAW
reddit = praw.Reddit(
    client_id=REDDIT_CLIENT_ID,
    client_secret=REDDIT_CLIENT_SECRET,
    user_agent=REDDIT_USER_AGENT
) if REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET else None

# Mock data for testing (if API fails)
def get_mock_posts():
    return [
        {
            "title": "Example Post 1",
            "subreddit": "AskReddit",
            "url": "https://reddit.com/r/AskReddit/comments/123456",
            "score": 12345,
            "thumbnail": "https://via.placeholder.com/150"
        },
        {
            "title": "Example Post 2",
            "subreddit": "funny",
            "url": "https://reddit.com/r/funny/comments/789abc",
            "score": 67890,
            "thumbnail": "https://via.placeholder.com/150"
        }
    ]

# Fetch top posts from all subreddits
def fetch_top_posts(time_filter="day", limit=100):
    if not reddit:
        return get_mock_posts()
    
    try:
        subreddits = reddit.subreddits.popular(limit=limit)
        posts = []
        
        for subreddit in subreddits:
            try:
                top_post = next(subreddit.top(time_filter=time_filter, limit=1))
                posts.append({
                    "title": top_post.title,
                    "subreddit": top_post.subreddit.display_name,
                    "url": top_post.url,
                    "score": top_post.score,
                    "thumbnail": top_post.thumbnail if top_post.thumbnail != "self" else None
                })
            except Exception:
                continue
        return posts
    except Exception:
        return get_mock_posts()

@app.route("/")
def index():
    time_filter = request.args.get("time", "day")
    return render_template("index.html", time_filter=time_filter)

@app.route("/api/posts")
def api_posts():
    time_filter = request.args.get("time", "day")
    posts = fetch_top_posts(time_filter, limit=100)
    return jsonify(posts)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)