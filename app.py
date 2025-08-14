from flask import Flask, render_template, request, redirect, url_for
import string, random

app = Flask(__name__)

# In-memory storage for URL mappings
url_mapping = {}

# Function to generate a random short code
def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        long_url = request.form.get("long_url")
        if long_url:
            short_code = generate_short_code()
            url_mapping[short_code] = long_url
            short_url = request.host_url + short_code
            return render_template("result.html", short_url=short_url)
    return render_template("index.html")

@app.route("/<short_code>")
def redirect_short_url(short_code):
    long_url = url_mapping.get(short_code)
    if long_url:
        return redirect(long_url)
    return "URL not found!", 404

if __name__ == "__main__":
    app.run(debug=True)
