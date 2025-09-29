from flask import Flask, render_template

# --- App Configuration ---
app = Flask(__name__)
# A secret key is needed for session management and flashing messages
app.config['SECRET_KEY'] = 'a_very_secret_key_that_should_be_changed'


# --- Routes ---
# This is a temporary route to make sure the app is working
@app.route("/")
@app.route("/home")
def home():
    return "<h1>Hello, World!</h1>"


# This allows you to run the app directly from the script
if __name__ == '__main__':
    app.run(debug=True)