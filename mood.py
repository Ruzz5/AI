import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QComboBox, QCheckBox, QGridLayout, QPushButton, QMessageBox
)
from PyQt6.QtGui import QFont, QPalette, QColor
from PyQt6.QtCore import Qt
from db_manager import DBManager
from therapist import TherapistChat, AIChatWindow

class MoodMonitorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mood & Mental Health Monitoring App")
        self.setGeometry(300, 100, 650, 650)

        self.db = DBManager()
        self.therapist = TherapistChat()

        self.central = QWidget()
        self.setCentralWidget(self.central)
        self.layout = QVBoxLayout()

        # Title
        self.title = QLabel("Mood & Mental Health Monitor")
        self.title.setFont(QFont("Press Start 2P", 14))
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setStyleSheet("color: red;")
        self.layout.addWidget(self.title)

        
        self.mood_label = QLabel("Select your mood:")
        self.mood_label.setStyleSheet("color: red;")
        self.mood_combo = QComboBox()
        self.mood_combo.addItems([
            "Happy", "Sad", "Anxious", "Stressed", "Calm",
            "Angry", "Depressed", "Tired", "Irritable"
        ])
        self.layout.addWidget(self.mood_label)
        self.layout.addWidget(self.mood_combo)

       
        self.symptoms_label = QLabel("Select your symptoms:")
        self.symptoms_label.setStyleSheet("color: red;")
        self.layout.addWidget(self.symptoms_label)

        self.symptoms = [
            "Anxiety", "Depression", "Stress", "Fatigue",
            "Mood swings", "Insomnia", "Irritability", "Lack of motivation"
        ]
        self.checkbox_layout = QGridLayout()
        self.checkbox_dict = {}
        for i, symptom in enumerate(self.symptoms):
            cb = QCheckBox(symptom)
            cb.setStyleSheet("color: red;")
            self.checkbox_layout.addWidget(cb, i // 2, i % 2)
            self.checkbox_dict[symptom] = cb
        self.layout.addLayout(self.checkbox_layout)

       
        self.notes_label = QLabel("Write your thoughts here:")
        self.notes_label.setStyleSheet("color: red;")
        self.notes_input = QTextEdit()
        self.notes_input.setStyleSheet("background-color: black; color: red;")
        self.layout.addWidget(self.notes_label)
        self.layout.addWidget(self.notes_input)

        
        self.btn_layout = QHBoxLayout()
        self.save_btn = QPushButton("Save")
        self.save_btn.setStyleSheet("background-color: red; color: black;")
        self.save_btn.clicked.connect(self.save_entry)
        self.clear_btn = QPushButton("Clear History")
        self.clear_btn.setStyleSheet("background-color: red; color: black;")
        self.clear_btn.clicked.connect(self.clear_fields)
        self.btn_layout.addWidget(self.save_btn)
        self.btn_layout.addWidget(self.clear_btn)
        self.layout.addLayout(self.btn_layout)

        
        self.entries_label = QLabel("Past Entries:")
        self.entries_label.setStyleSheet("color: red;")
        self.entries_display = QTextEdit()
        self.entries_display.setReadOnly(True)
        self.entries_display.setStyleSheet("background-color: black; color: red;")
        self.layout.addWidget(self.entries_label)
        self.layout.addWidget(self.entries_display)

        
        self.ai_btn = QPushButton("Talk to AI Therapist")
        self.ai_btn.setStyleSheet("background-color: red; color: black;")
        self.ai_btn.clicked.connect(self.open_ai_chat)
        self.layout.addWidget(self.ai_btn)

        self.central.setLayout(self.layout)

      
        self.load_entries()

        palette = QPalette()
        palette.setColor(QPalette.ColorRole.Window, QColor(0, 0, 0))
        self.setPalette(palette)

    #Functions 
    def save_entry(self):
        mood = self.mood_combo.currentText()
        selected_symptoms = [s for s, cb in self.checkbox_dict.items() if cb.isChecked()]
        notes = self.notes_input.toPlainText().strip()
        self.db.save_entry(mood, selected_symptoms, notes)
        self.load_entries()
        QMessageBox.information(self, "Saved", "Entry saved successfully!")

    def load_entries(self):
        rows = self.db.load_entries()
        self.entries_display.clear()
        for row in rows:
            self.entries_display.append(f"[{row[0]}] Mood: {row[1]}, Symptoms: {row[2]}, Notes: {row[3]}\n")

    def clear_fields(self):
       
        self.entries_display.clear()

    def open_ai_chat(self):
        if not self.therapist.model_loaded:
            self.entries_display.append("[AI Therapist not available. Place model in folder.]\n")
            return
        self.chat_window = AIChatWindow(self.therapist)
        self.chat_window.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MoodMonitorApp()
    window.show()
    sys.exit(app.exec())
