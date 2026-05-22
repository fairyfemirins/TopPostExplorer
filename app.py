#!/usr/bin/env python3
"""
TopPostExplorer - A web application to display the top post from every subreddit on Reddit.
"""

from flask import Flask, render_template, jsonify
import praw
import sqlite3
import os

app = Flask(__name__)

# Initialize SQLite database for caching
DATABASE = 'subreddits.db'

def init_db():
    """Initialize the SQLite database for caching subreddit data."""
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('''
        CREATE TABLE IF NOT EXISTS subreddits (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            top_post_title TEXT,
            top_post_url TEXT,
            top_post_score INTEGER,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        conn.execute('''
        CREATE TABLE IF NOT EXISTS app_state (
            key TEXT PRIMARY KEY,
            value TEXT
        )
        ''')
        conn.commit()


def get_reddit_instance():
    """Initialize and return a Reddit instance using PRAW."""
    return praw.Reddit(
        client_id=os.getenv('REDDIT_CLIENT_ID', ''),
        client_secret=os.getenv('REDDIT_CLIENT_SECRET', ''),
        user_agent='TopPostExplorer/1.0 by Femirins'
    )


def fetch_top_post(subreddit_name):
    """Fetch the top post from a given subreddit."""
    reddit = get_reddit_instance()
    try:
        subreddit = reddit.subreddit(subreddit_name)
        top_post = next(subreddit.top(limit=1))
        return {
            'title': top_post.title,
            'url': top_post.url,
            'score': top_post.score
        }
    except Exception as e:
        print(f"Error fetching top post from {subreddit_name}: {e}")
        return None


def cache_subreddit_data(subreddit_name, post_data):
    """Cache subreddit data in the SQLite database."""
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('''
        INSERT OR REPLACE INTO subreddits (id, name, top_post_title, top_post_url, top_post_score)
        VALUES (?, ?, ?, ?, ?)
        ''', (subreddit_name, subreddit_name, post_data['title'], post_data['url'], post_data['score']))
        conn.commit()


def get_cached_subreddit_data(subreddit_name):
    """Retrieve cached subreddit data from the database."""
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.execute('''
        SELECT top_post_title, top_post_url, top_post_score FROM subreddits WHERE name = ?
        ''', (subreddit_name,))
        return cursor.fetchone()


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/api/top-posts')
def api_top_posts():
    """API endpoint to fetch top posts from subreddits."""
    reddit = get_reddit_instance()
    subreddits = reddit.subreddits.default()
    top_posts = []

    for subreddit in subreddits:
        cached_data = get_cached_subreddit_data(subreddit.display_name)
        if cached_data:
            top_posts.append({
                'subreddit': subreddit.display_name,
                'title': cached_data[0],
                'url': cached_data[1],
                'score': cached_data[2]
            })
        else:
            post_data = fetch_top_post(subreddit.display_name)
            if post_data:
                cache_subreddit_data(subreddit.display_name, post_data)
                top_posts.append({
                    'subreddit': subreddit.display_name,
                    'title': post_data['title'],
                    'url': post_data['url'],
                    'score': post_data['score']
                })

    return jsonify(top_posts)


if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5001)