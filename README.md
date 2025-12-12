# Car Dealership AI Assistant Chatbot

An intelligent **AI-powered virtual assistant** designed for car dealerships to automate customer interactions, answer vehicle inquiries, and improve lead conversion. Built with Django, machine learning APIs, and a clean frontend interface.

---

## 🚗 Overview

The **Car Dealership AI Assistant Chatbot** helps dealerships offer instant customer support by:

* Answering questions about available vehicles
* Providing pricing, mileage, and model details
* Assisting customers in choosing the right car
* Responding 24/7 with automated, human-like replies
* Improving lead capture and customer engagement

---

## ✨ Features

* **Smart Vehicle Search** – Find cars by make, model, year, and price.
* **Instant Q&A** – Answers common dealership questions.
* **AI-Powered Responses** – Uses LLM to provide accurate, readable answers.
* **Vehicle Database Integration** – Fetch real-time vehicle data from Django backend.
* **User-Friendly Chat Interface** – Clean UI for smooth conversation.
* **Mobile Responsive** – Works on all devices.
* **Lead Capture** – Option to collect name, phone, or email.
* **Support for Custom Prompts** – Dealership can configure tone and response style.

---

## 🛠 Tech Stack

* **Backend:** Django, Django REST Framework
* **AI Engine:** Google Gemini / OpenAI API (depending on setup)
* **Frontend:** HTML, Tailwind CSS, JavaScript
* **Database:** SQLite / MySQL / PostgreSQL
* **Deployment:** Render, Railway, or AWS (optional)

---

## 📂 Project Structure

```
car-dealership-ai-assistant/
├── backend/
│   ├── manage.py
│   ├── chatbot/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── ai_service.py
│   │   └── serializers.py
│   ├── settings.py
│   └── vehicle_data/
│       ├── models.py
│       ├── views.py
│       └── urls.py
├── frontend/
│   ├── index.html
│   ├── chat.js
│   ├── styles.css
│   └── components/
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/ianmukuna97/ai_chatbot.git
cd ai_chatbot
```

### 2️⃣ Backend Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations:

```bash
python manage.py migrate
```

Start server:

```bash
python manage.py runserver
```

### 3️⃣ Environment Variables

Create a `.env` file:

```
AI_API_KEY=your_api_key_here
DEALERSHIP_NAME="Your Dealership"
```

---

## 🧠 How It Works

1. User asks a question in the chat UI.
2. Frontend sends the message to the Django API.
3. Django forwards the prompt and vehicle data (if needed) to the AI model.
4. AI generates a dealership-friendly response.
5. The reply is displayed in the chat interface.

---

## 📘 Example Use Cases

* “Show me SUVs under $30,000.”
* “Does the Toyota Corolla 2023 have good fuel economy?”
* “Do you offer financing options?”
* “Which cars are suitable for families?”

---

## 🔮 Future Enhancements

* Integration with WhatsApp & Messenger
* Voice-based assistant
* CRM integration (HubSpot, Zoho, etc.)
* Test-drive booking automation

---

## 🤝 Contributions

Contributions are welcome! Feel free to open issues or submit pull requests.

---

## ⭐ Support

If this project inspires you, give it a ⭐ on GitHub!
