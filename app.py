from flask import Flask, render_template
import praw
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Initialize Reddit API
reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
    user_agent=os.getenv("REDDIT_USER_AGENT")
)

@app.route("/")
def home():
    # Fetch top posts from default subreddits (for demo)
    subreddits = reddit.subreddits.default(limit=10)
    top_posts = []
    
    for subreddit in subreddits:
        try:
            top_post = next(subreddit.top(limit=1))
            top_posts.append({
                "title": top_post.title,
                "url": top_post.url,
                "subreddit": subreddit.display_name,
                "score": top_post.score
            })
        except Exception as e:
            print(f"Error fetching top post from {subreddit.display_name}: {e}")
    
    return render_template("index.html", posts=top_posts)

if __name__ == "__main__":
    app.run(debug=True)