# tools.py

def suggest_career(user_input):
    text = user_input.lower()

    if "python" in text or "coding" in text or "programming" in text:
        return "You can become a Python Developer, Data Scientist, or AI Engineer."

    elif "design" in text or "photoshop" in text or "ui" in text:
        return "You can become a UI/UX Designer or Graphic Designer."

    elif "marketing" in text or "sales" in text:
        return "You can become a Digital Marketer or Sales Manager."

    elif "math" in text or "analysis" in text:
        return "You can become a Data Analyst or Financial Analyst."

    elif "video" in text or "editing" in text:
        return "You can become a Video Editor or Content Creator."

    else:
        return "Try learning Python, Communication Skills, and Data Analysis to explore more careers."