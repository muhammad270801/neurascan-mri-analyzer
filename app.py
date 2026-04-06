import os
import json
import base64
import anthropic
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def analyze_mri(image_data, media_type):
    """
    Sends the MRI image to Claude Vision for analysis.
    Claude actually looks at the image — no fake ML model.
    """

    prompt = """You are an expert neuroradiologist AI assistant analyzing a brain MRI scan.

Carefully examine this brain MRI image and provide your analysis.

Respond ONLY with a valid JSON object in this exact format:
{
  "verdict": "TUMOR DETECTED" or "NO TUMOR DETECTED" or "UNCERTAIN",
  "confidence": <number 0-100>,
  "tumor_type": "<glioma / meningioma / pituitary / no tumor / uncertain>",
  "location": "<describe location in brain if tumor present, or 'N/A'>",
  "size_estimate": "<small/medium/large or 'N/A'>",
  "observations": "<2-3 sentences describing what you see in the MRI>",
  "recommendation": "<what the patient should do next>",
  "is_mri": <true or false — is this actually a brain MRI image?>
}

Important rules:
- If the image is NOT a brain MRI scan, set is_mri to false and verdict to UNCERTAIN
- Be honest about uncertainty — medical AI must never overclaim
- Base your analysis purely on what you visually observe in the image
- If image quality is poor, mention it in observations
"""

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": image_data
                        }
                    },
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            }
        ]
    )

    result_text = response.content[0].text.strip()

    # Strip markdown fences if present
    if result_text.startswith("```"):
        result_text = result_text.split("```")[1]
        if result_text.startswith("json"):
            result_text = result_text[4:]
    result_text = result_text.strip()

    return json.loads(result_text)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    if 'image' not in request.files:
        return jsonify({"error": "No image uploaded."}), 400

    file = request.files['image']

    if file.filename == '':
        return jsonify({"error": "No file selected."}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Invalid file type. Upload PNG, JPG, or JPEG."}), 400

    # Check file size (max 5MB)
    file.seek(0, 2)
    size = file.tell()
    file.seek(0)
    if size > 5 * 1024 * 1024:
        return jsonify({"error": "File too large. Max 5MB."}), 400

    # Read and encode image as base64
    image_bytes = file.read()
    image_b64 = base64.standard_b64encode(image_bytes).decode('utf-8')

    # Determine media type
    ext = file.filename.rsplit('.', 1)[1].lower()
    media_type_map = {
        'jpg': 'image/jpeg',
        'jpeg': 'image/jpeg',
        'png': 'image/png',
        'webp': 'image/webp'
    }
    media_type = media_type_map.get(ext, 'image/jpeg')

    try:
        result = analyze_mri(image_b64, media_type)
        return jsonify(result)
    except json.JSONDecodeError:
        return jsonify({"error": "AI response parsing failed. Please try again."}), 500
    except anthropic.AuthenticationError:
        return jsonify({"error": "Invalid API key. Check your ANTHROPIC_API_KEY in .env file."}), 401
    except Exception as e:
        return jsonify({"error": f"Analysis failed: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
