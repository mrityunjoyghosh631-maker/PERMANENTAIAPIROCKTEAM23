from flask import Flask, request, jsonify
import g4f

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "status": "active",
        "message": "Permanent AI API is running!",
        "endpoint": "/get_ai?question=Your question",
        "developer": "@anirbangamingz"
    })

@app.route('/get_ai', methods=['GET'])
def get_ai():
    question = request.args.get('question')
    
    if not question:
        return jsonify({
            "error": "Question parameter is required",
            "example": "/get_ai?question=What is AI?"
        }), 400
    
    try:
        # g4f se AI response
        response = g4f.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": question}]
        )
        return jsonify({
            "answer": response,
            "question": question,
            "status": "success"
        })
    except Exception as e:
        return jsonify({
            "error": str(e),
            "status": "failed"
        }), 500

# ⚠️ YEH HANDLER VERCEL KE LIYE ZAROORI HAI
def handler(request):
    return app(request)

if __name__ == '__main__':
    app.run(debug=True)