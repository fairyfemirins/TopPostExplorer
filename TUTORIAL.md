# Reproducible Tutorial: TopPostExplorer

This tutorial guides you through reproducing the TopPostExplorer project from scratch.

## Step 1: Set Up the Project
1. Create a project directory:
   ```bash
   mkdir -p ~/projects/TopPostExplorer && cd ~/projects/TopPostExplorer
   ```

2. Create a virtual environment and activate it:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # venv\Scripts\activate  # Windows
   ```

## Step 2: Install Dependencies
1. Create a `requirements.txt` file:
   ```txt
   flask==3.0.0
   praw==7.7.1
   python-dotenv==1.0.0
   ```

2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Step 3: Develop the Backend
1. Create `app.py` with the following content:
   ```python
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
   ```

## Step 4: Develop the Frontend
1. Create a `templates` directory:
   ```bash
   mkdir -p templates
   ```

2. Create `templates/index.html` with the following content:
   ```html
   <!DOCTYPE html>
   <html lang="en">
   <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>TopPostExplorer</title>
       <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
       <style>
           body {
               padding: 20px;
               background-color: #f8f9fa;
           }
           .post-card {
               margin-bottom: 20px;
               border-left: 4px solid #0d6efd;
           }
           .subreddit-name {
               font-weight: bold;
               color: #0d6efd;
           }
       </style>
   </head>
   <body>
       <div class="container">
           <h1 class="text-center mb-4">TopPostExplorer</h1>
           <p class="text-center">Displaying the top post from every default subreddit.</p>
           <div id="posts-container" class="row">
               <!-- Posts will be loaded here -->
           </div>
       </div>

       <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
       <script>
           document.addEventListener('DOMContentLoaded', function() {
               fetch('/api/top-posts')
                   .then(response => response.json())
                   .then(data => {
                       const container = document.getElementById('posts-container');
                       data.forEach(post => {
                           const postElement = document.createElement('div');
                           postElement.className = 'col-md-6';
                           postElement.innerHTML = `
                               <div class="card post-card">
                                   <div class="card-body">
                                       <h5 class="card-title"><a href="${post.url}" target="_blank">${post.title}</a></h5>
                                       <p class="card-text">
                                           <span class="subreddit-name">r/${post.subreddit}</span>
                                           <span class="badge bg-primary">Score: ${post.score}</span>
                                       </p>
                                   </div>
                               </div>
                           `;
                           container.appendChild(postElement);
                       });
                   })
                   .catch(error => console.error('Error fetching top posts:', error));
           });
       </script>
   </body>
   </html>
   ```

## Step 5: Run the Application
1. Set up Reddit API credentials by creating a `.env` file:
   ```env
   REDDIT_CLIENT_ID=your_client_id
   REDDIT_CLIENT_SECRET=your_client_secret
   ```

2. Run the application:
   ```bash
   python app.py
   ```

3. Open your browser and navigate to:
   ```
   http://127.0.0.1:5001
   ```

## Step 6: Verify the Application
- The application should display the top post from every default subreddit.
- The posts should be clickable and redirect to the original Reddit post.

## Troubleshooting
- **Reddit API Errors:** Ensure your `.env` file contains valid Reddit API credentials.
- **Port Conflicts:** If port `5001` is in use, change the port in `app.py`.
- **Database Errors:** Delete `subreddits.db` and restart the application to reinitialize the database.