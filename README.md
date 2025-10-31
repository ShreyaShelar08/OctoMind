# 🐙 OctoMind

**OctoMind** is an AI-powered web application that detects human emotions from text input using Natural Language Processing (NLP).  
It analyzes the tone and sentiment of the user’s message and displays the detected emotion instantly in a smooth and interactive way.

---

## 🚀 Features
- 🎭 **Emotion Detection:** Detects emotions like happiness, sadness, anger, fear, and surprise from text.
- ⚡ **Real-Time Analysis:** Processes user input instantly using Flask backend.
- 🌐 **Interactive Interface:** Clean and responsive UI built with HTML, CSS, and JavaScript.
- 🔗 **Flask Integration:** Connects frontend and backend seamlessly for emotion prediction.

---

## 🧠 Tech Stack
- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python (Flask)  
- **Libraries Used:** Flask, NLP/Emotion Detection Library (like TextBlob or similar)

---

## ⚙️ How It Works
1. The user enters text in the input box.  
2. The text is sent to the Flask backend.  
3. The backend analyzes it using an NLP-based model.  
4. The detected emotion is returned and displayed on the screen.

---

## 💡 Future Improvements
- Add voice emotion detection.  
- Improve accuracy using deep learning models.  
- Provide suggestions or motivational quotes based on the detected mood.

---

## 🛠️ Setup Instructions

Follow these steps to run **OctoMind** locally on your system:

```bash
# 1. Clone this repository
git clone https://github.com/your-username/OctoMind.git
cd OctoMind

# 2. Create a virtual environment
python -m venv venv

# 3. Activate the virtual environment (Windows)
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the Flask app
python app.py

# 6. Open in browser
http://127.0.0.1:5000/
