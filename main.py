#Install pywebview - run this command -> pip install pywebview

import webview
import random
import string

class Api:
    def generate(self, params):
        try:
            length = int(params["length"])
            if not (4 <= length <= 50):
                return "Length must be between 4 and 50"
                
            lower = params.get("lower", False)
            upper = params.get("upper", False)
            digits = params.get("digits", False)
            symbols = params.get("symbols", False)
            
            characters = ""
            if lower: characters += string.ascii_lowercase
            if upper: characters += string.ascii_uppercase
            if digits: characters += string.digits
            if symbols: characters += string.punctuation

            if not characters:
                return "Select at least one option!"

            # Ensure at least one character from each selected type
            password = []
            if lower:
                password.append(random.choice(string.ascii_lowercase))
            if upper:
                password.append(random.choice(string.ascii_uppercase))
            if digits:
                password.append(random.choice(string.digits))
            if symbols:
                password.append(random.choice(string.punctuation))
                
            # Fill the rest randomly
            remaining_length = length - len(password)
            password.extend(random.choice(characters) for _ in range(remaining_length))
            
            # Shuffle the password
            random.shuffle(password)
            return ''.join(password)
            
        except Exception as e:
            return f"Error: {str(e)}"

        characters = ""
        if lower: characters += string.ascii_lowercase
        if upper: characters += string.ascii_uppercase
        if digits: characters += string.digits
        if symbols: characters += string.punctuation

        if not characters:
            return "Select at least one option!"

        password = ''.join(random.choice(characters) for _ in range(length))
        return password

if __name__ == "__main__":
    api = Api()
    webview.create_window("Password Generator", "index.html", js_api=api)
    webview.start()
