# HR Agent service skeleton
from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route('/api/answer_policy', methods=['POST'])
def answer_policy():
    payload = request.json
    # Steps: embed query, vector search HR policy docs, call Gemini for answer + confidence
    return jsonify({'answer': 'Refer to policy section 4.2.1: flexible leave rules apply.', 'confidence': 0.91})

if __name__ == '__main__':
    app.run(port=8100)
