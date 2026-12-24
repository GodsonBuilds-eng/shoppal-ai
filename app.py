from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Load menu
with open('price_list.json') as f:
    data = json.load(f)

MENU = {item['item'].lower(): item['price'] for item in data['menu']}

@app.route('/')
def home():
    return "ShopPal AI is running - Mama's Kitchen, Abuja"

@app.route('/webhook', methods=['POST'])
def webhook():
    msg = request.json.get('message', '').lower()
    reply = "Hello, Mama's Kitchen! Na ShopPal dey talk. Wetin you wan order? Send MENU to see menu."

    if 'menu' in msg:
        reply = "OUR MENU:\n"
        for item in data['menu']:
            reply += f"- {item['item']} = N{item['price']}\n"
        reply += f"\nDelivery fee = N{data['delivery_fee']}, Time = {data['delivery_time']}"
    elif 'jollof' in msg:
        reply = "Jollof Rice + Chicken na N4500. How many you wan? Add delivery N1500."
    elif 'fried rice' in msg:
        reply = "Fried Rice + Chicken na N4500. How many you wan?"
    elif 'ofada' in msg:
        reply = "Ofada + Assorted na N5000. How many you wan?"
    elif 'hello' in msg or 'hi' in msg or 'good' in msg:
        reply = "Hello! Welcome to Mama's Kitchen, Abuja. Wetin you wan chop today? Type MENU."

    return jsonify({"reply": reply})

if __name__ == '__main__':
    app.run(debug=True)
