import random

def get_daily_quote():
    """
    Get a random motivational quote
    """
    quotes = [
        {
            "content": "The only way to do great work is to love what you do.",
            "author": "Steve Jobs"
        },
        {
            "content": "Success is not final, failure is not fatal: It is the courage to continue that counts.",
            "author": "Winston Churchill"
        },
        {
            "content": "Believe you can and you're halfway there.",
            "author": "Theodore Roosevelt"
        },
        {
            "content": "The future belongs to those who believe in the beauty of their dreams.",
            "author": "Eleanor Roosevelt"
        },
        {
            "content": "The only limit to our realization of tomorrow is our doubts of today.",
            "author": "Franklin D. Roosevelt"
        }
    ]
    return random.choice(quotes)

def get_travel_tip():
    """
    Get a random travel tip
    """
    tips = [
        "🚶 Leave 10 minutes earlier to avoid stress and be more relaxed when you arrive.",
        "🌧️ Check the weather forecast before heading out to be prepared for any conditions.",
        "🌂 Keep an umbrella in your bag during rainy seasons to stay dry.",
        "🚌 Use public transport to reduce your carbon footprint when possible.",
        "🚶 Walk or bike for short trips to stay active and help the environment.",
        "🗺️ Plan your route in advance to avoid getting lost and save time.",
        "💧 Carry a reusable water bottle to stay hydrated on the go.",
        "⏰ Use a travel app to check for delays or disruptions before you leave.",
        "👟 Wear comfortable shoes for walking, especially if you'll be on your feet a lot.",
        "🔑 Keep important items like keys, wallet, and phone in a secure, easy-to-reach place."
    ]
    return random.choice(tips)