# TopPostExplorer

A web application to display the top post from every default subreddit on Reddit. This project aims to provide a quick overview of trending content across all subreddits, avoiding the bias of default subreddits.

## Features
- Fetches the top post from every default subreddit.
- Caches subreddit data to reduce API calls.
- Simple and intuitive frontend using Bootstrap.

## Technical Stack
- **Backend:** Python (Flask)
- **Frontend:** HTML, CSS, JavaScript (Bootstrap)
- **API:** Reddit API (PRAW)
- **Database:** SQLite (for caching)

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Femirins/TopPostExplorer.git
   cd TopPostExplorer
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # venv\Scripts\activate  # Windows
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up Reddit API credentials:
   - Create a `.env` file in the project root:
     ```env
     REDDIT_CLIENT_ID=your_client_id
     REDDIT_CLIENT_SECRET=your_client_secret
     ```

5. Run the application:
   ```bash
   python app.py
   ```

6. Open your browser and navigate to:
   ```
   http://127.0.0.1:5001
   ```

## Project Structure
```
TopPostExplorer/
├── app.py                # Flask application
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html        # Frontend interface
└── subreddits.db        # SQLite database (auto-created)
```

## How It Works
1. The Flask application initializes an SQLite database to cache subreddit data.
2. The `/api/top-posts` endpoint fetches the top post from every default subreddit using the Reddit API.
3. The frontend displays the fetched posts in a responsive grid layout.

## License
This project is licensed under the MIT License.