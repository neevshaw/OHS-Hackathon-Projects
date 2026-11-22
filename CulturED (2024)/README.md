# CulturED (2024)

CulturED is a website for learning about a culture without having to dig through dozens of sources. Pick a culture from the dropdown (Indian culture is currently implemented) and explore it through five sections:

- **Country**: background on the country
- **Cuisine**: an overview of the food and common recipes
- **Celebrate**: major holidays and festivals
- **Cultivate**: a quiz to test your knowledge, plus extra fun facts
- **Connect**: a community board where people can post a request for help with a cultural topic. When someone volunteers to help, the post is removed and the volunteer sees the poster's preferred contact info.

## Stack

- Flask with Jinja templates
- Flask-SQLAlchemy with a local SQLite database (`posts.db`) for Connect posts
- Bootstrap 5

## Running

```bash
pip install flask flask-sqlalchemy
python server.py
```

Then open http://127.0.0.1:5000. The database tables are created the first time the app starts.
