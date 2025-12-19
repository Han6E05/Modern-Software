from flask import Flask, request, render_template, jsonify
import os
import tempfile
from roboflow import Roboflow
import os
os.environ["ROBOFLOW_API_KEY"] = "WDzeHdxDRzSHY4S00CBM"
app = Flask(__name__)

# Expect ROBOFLOW_API_KEY in env
API_KEY = os.environ.get("ROBOFLOW_API_KEY")
if not API_KEY:
    raise RuntimeError("Set ROBOFLOW_API_KEY environment variable before running the app.")

# Configure your Roboflow project here
# Replace these strings with your project slug, version (int), and optional workspace slug
ROBOFLOW_WORKSPACE = None   # e.g. "my-workspace" or None
PROJECT_SLUG = "your-project-slug"
MODEL_VERSION = 1  # integer

# Initialize Roboflow client and model once at startup
rf = Roboflow(api_key=API_KEY)
if ROBOFLOW_WORKSPACE:
    project = rf.workspace(ROBOFLOW_WORKSPACE).project(PROJECT_SLUG)
else:
    # If your account uses the default workspace, rf.workspace() may work; using rf.workspace().project(...) is common
    project = rf.workspace().project(PROJECT_SLUG)
model = project.version(int(MODEL_VERSION)).model

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if "image" not in request.files:
        return jsonify({"error": "No image file provided"}), 400

    f = request.files["image"]
    if f.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    # Save to a temporary file because Roboflow hosted SDK commonly accepts a file path
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        tmp_name = tmp.name
        f.save(tmp_name)

    try:
        # Call the Roboflow hosted model. You can tune confidence and overlap if needed.
        # Many SDK versions return a Response-like object with .json(), or a dict directly.
        resp = model.predict(tmp_name, confidence=40, overlap=30)  # adjust thresholds as needed
        try:
            j = resp.json()
        except Exception:
            j = resp  # some versions already return dict

        # Return the JSON payload to the client (browser will draw).
        return jsonify(j)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        # cleanup temp file
        try:
            os.unlink(tmp_name)
        except Exception:
            pass

if __name__ == "__main__":
    # For production use a WSGI server. This is for local/demo only.
    app.run(host="0.0.0.0", port=5000, debug=True)
