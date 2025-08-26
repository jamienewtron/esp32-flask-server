from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

FIREBASE_URL = "https://preserv-5e80e-default-rtdb.asia-southeast1.firebasedatabase.app/data.json"

@app.route('/upload', methods=['POST'])
def upload():
    try:
        data = request.get_json(force=True)
        print(f"Received from ESP32: {data}")

        # Send data to Firebase
        r = requests.put(FIREBASE_URL, json=data)
        print(f"Sent to Firebase, status: {r.status_code}")

        return jsonify({"status": "ok", "firebase_status": r.status_code})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
