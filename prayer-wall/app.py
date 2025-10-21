# 1. Import Flask
from flask import Flask, render_template

# 2. Create the Flask app
app = Flask(__name__)

# 3. Define a route for the home page
@app.route('/')
def home():
    # This looks for a file named "index.html" in the "templates" folder
    return render_template('index.html')

# 4. Another route for the /prayer page
@app.route('/prayer')
def prayer():
    return render_template('prayer.html')

# 5. Run the app
if __name__ == '__main__':
    app.run(debug=True)
