from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple chatbot response logic
def get_bot_response(user_input):
    user_input = user_input.lower()
    if 'hello' in user_input or 'hi' in user_input:
        return "Hello! How can I help you today?"
	
    elif 'name' in user_input:
        return "I am your chatbot assistant, you can call me Clanker."
    elif 'bye' in user_input:
        return "Goodbye! Have a great day."
    else:
        return "I'm sorry, I didn't understand that. Can you rephrase?"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_response():
    user_input = request.json.get("message")
    response = get_bot_response(user_input)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)
