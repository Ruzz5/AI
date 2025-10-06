import os
from PyQt6.QtWidgets import ( QWidget, QVBoxLayout, QTextEdit, QLineEdit, QPushButton)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

class TherapistChat:
    def __init__(self):
        self.model_loaded = False
        try:
            from gpt4all import GPT4All
            model_path = os.path.join(os.path.dirname(__file__), "qwen2-1_5b-instruct-q4_0.gguf")
            if not os.path.exists(model_path):
                raise FileNotFoundError(f"Model not found at: {model_path}")
            self.model = GPT4All(model_path, device="cpu")
            self.model_loaded = True
            print("Therapist AI model loaded.")
        except Exception as e:
            self.model = None
            print("AI not available:", e)

    def chat(self, message: str) -> str:
        if not self.model_loaded:
            return "[AI not loaded]"
        try:
            with self.model.chat_session() as session:
                reply = session.generate(
                    prompt=f"User: {message}\nTherapist:",
                    max_tokens=150
                )
            return reply
        except Exception as e:
            return f"[Error generating response: {e}]"

class AIChatWindow(QWidget):
    def __init__(self, therapist: TherapistChat):
        super().__init__()
        self.therapist = therapist
        self.setWindowTitle("Talk to AI Therapist")
        self.setGeometry(300, 100, 500, 500)

        layout = QVBoxLayout()

        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setFont(QFont("Consolas", 10))
        self.chat_display.setStyleSheet("background-color: black; color: red; padding: 10px;")

        self.input_field = QLineEdit()
        self.input_field.setFont(QFont("Consolas", 10))
        self.input_field.setStyleSheet("background-color: black; color: red;")
        self.input_field.setPlaceholderText("Type your thoughts here...")

        self.send_btn = QPushButton("Send")
        self.send_btn.setFont(QFont("Press Start 2P", 8))
        self.send_btn.setStyleSheet("background-color: red; color: black;")
        self.send_btn.clicked.connect(self.send_message)

        layout.addWidget(self.chat_display)
        layout.addWidget(self.input_field)
        layout.addWidget(self.send_btn)

        self.setLayout(layout)

    def send_message(self):
        user_message = self.input_field.text().strip()
        if not user_message:
            return

        self.chat_display.append(f"<b>You:</b> {user_message}")
        self.input_field.clear()

        ai_reply = self.therapist.chat(user_message)
        self.chat_display.append(f"<b>Therapist:</b> {ai_reply}\n")
        self.chat_display.verticalScrollBar().setValue(self.chat_display.verticalScrollBar().maximum())
