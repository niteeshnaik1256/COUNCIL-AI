from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QTextEdit,
    QLineEdit,
)

from PySide6.QtCore import Qt
from app.agents.ollama_worker import OllamaWorker

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Council AI")
        self.setMinimumSize(1100, 750)

        self.is_conference_active = False
        self.is_microphone_active = False

        self.setup_ui()

    def setup_ui(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        sidebar = self.create_sidebar()
        content = self.create_main_content()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

        sidebar.setFixedWidth(230)

    def create_sidebar(self):

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")

        layout = QVBoxLayout(sidebar)

        title = QLabel("◈ COUNCIL AI")
        title.setObjectName("app_title")

        new_room = QPushButton("+ New Conference")
        dashboard = QPushButton("Dashboard")
        history = QPushButton("History")
        settings = QPushButton("Settings")

        new_room.clicked.connect(self.new_conference)

        layout.addWidget(title)
        layout.addSpacing(30)
        layout.addWidget(new_room)
        layout.addWidget(dashboard)
        layout.addWidget(history)
        layout.addStretch()
        layout.addWidget(settings)

        return sidebar

    def create_main_content(self):

        content = QWidget()
        layout = QVBoxLayout(content)

        # Header

        header = QLabel("AI Conference Room")
        header.setObjectName("page_title")

        subtitle = QLabel(
            "Bring multiple AI assistants together."
        )

        self.status_label = QLabel("● Conference Offline")
        self.status_label.setObjectName("conference_status")

        # Participants

        participants_title = QLabel("Participants")

        participants_layout = QHBoxLayout()

        participants = [
            ("ChatGPT", "OpenAI"),
            ("Claude", "Anthropic"),
            ("Gemini", "Google"),
        ]

        for name, company in participants:

            card = self.create_participant_card(
                name,
                company
            )

            participants_layout.addWidget(card)

        # Conversation

        conversation_title = QLabel("Conversation")

        self.conversation = QTextEdit()

        self.conversation.setReadOnly(True)

        self.conversation.setPlaceholderText(
            "Your conference conversation will appear here..."
        )

        # Message input

        input_layout = QHBoxLayout()

        self.message_input = QLineEdit()

        self.message_input.setPlaceholderText(
            "Ask something to the AI council..."
        )

        self.message_input.returnPressed.connect(
            self.send_message
        )

        self.send_button = QPushButton("Send")
        self.send_button.clicked.connect(self.send_message)
        input_layout.addWidget(self.message_input)
        input_layout.addWidget(self.send_button)

        # Conference controls

        controls_layout = QHBoxLayout()

        self.start_button = QPushButton(
            "Start Conference"
        )

        self.start_button.setObjectName("start_button")

        self.start_button.clicked.connect(
            self.start_conference
        )

        self.voice_button = QPushButton("🎙 Voice")

        self.voice_button.clicked.connect(
            self.toggle_microphone
        )

        end_button = QPushButton("End Conference")

        end_button.clicked.connect(
            self.end_conference
        )

        controls_layout.addWidget(self.start_button)
        controls_layout.addWidget(self.voice_button)
        controls_layout.addWidget(end_button)

        # Assemble layout

        layout.addWidget(header)
        layout.addWidget(subtitle)
        layout.addWidget(self.status_label)

        layout.addSpacing(20)

        layout.addWidget(participants_title)
        layout.addLayout(participants_layout)

        layout.addSpacing(20)

        layout.addWidget(conversation_title)
        layout.addWidget(self.conversation)

        layout.addLayout(input_layout)
        layout.addLayout(controls_layout)

        return content

    def create_participant_card(self, name, company):

        card = QFrame()
        card.setObjectName("participant_card")

        layout = QVBoxLayout(card)

        name_label = QLabel(name)
        name_label.setObjectName("participant_name")

        company_label = QLabel(company)

        status_label = QLabel("● Not connected")

        status_label.setObjectName(
            "participant_status"
        )

        layout.addWidget(name_label)
        layout.addWidget(company_label)
        layout.addSpacing(10)
        layout.addWidget(status_label)

        return card

    # ==========================
    # CONFERENCE FUNCTIONALITY
    # ==========================

    def start_conference(self):

        self.is_conference_active = True

        self.status_label.setText(
            "● Conference Active"
        )

        self.start_button.setText(
            "Conference Running"
        )

        self.conversation.append(
            "System: Conference started."
        )

    def end_conference(self):

        if not self.is_conference_active:
            return

        self.is_conference_active = False
        self.is_microphone_active = False

        self.status_label.setText(
            "● Conference Offline"
        )

        self.start_button.setText(
            "Start Conference"
        )

        self.voice_button.setText(
            "🎙 Voice"
        )

        self.conversation.append(
            "System: Conference ended."
        )

    def send_message(self):

        message = self.message_input.text().strip()

        if not message:
            return

        self.conversation.append(
            f"<b>You:</b> {message}"
        )

        self.message_input.clear()
        self.message_input.setEnabled(False)
        self.send_button.setEnabled(False)

        self.conversation.append("<b>Gemma:</b> Thinking...")

        # Start AI worker
        self.ollama_worker = OllamaWorker(message)

        self.ollama_worker.response_received.connect(
            self.display_ai_response
        )
        self.ollama_worker.error_occurred.connect(
            self.display_ai_error
        )

        self.ollama_worker.finished.connect(
            self.on_ai_finished
        )

        self.ollama_worker.start()

    def display_ai_response(self, response):
        self.conversation.append(f"<b>Gemma 3:4B:</b> {response}")

    def display_ai_error(self, error):
        self.conversation.append(
            f"<b>Gemma 3:4B:</b> Unable to respond. {error}"
        )

    def on_ai_finished(self):

        self.message_input.setEnabled(True)
        self.send_button.setEnabled(True)

        self.message_input.setFocus()
        self.ollama_worker = None

    def closeEvent(self, event):
        worker = getattr(self, "ollama_worker", None)
        if worker is not None and worker.isRunning():
            self.status_label.setText("● Waiting for local model to finish…")
            worker.wait()
        event.accept()

    def toggle_microphone(self):

        self.is_microphone_active = (
            not self.is_microphone_active
        )

        if self.is_microphone_active:

            self.voice_button.setText(
                "🔴 Mic Active"
            )

            self.conversation.append(
                "System: Microphone enabled (simulation)."
            )

        else:

            self.voice_button.setText(
                "🎙 Voice"
            )

            self.conversation.append(
                "System: Microphone disabled."
            )

    def new_conference(self):

        self.conversation.clear()

        self.is_conference_active = False
        self.is_microphone_active = False

        self.status_label.setText(
            "● Conference Offline"
        )

        self.start_button.setText(
            "Start Conference"
        )

        self.voice_button.setText(
            "🎙 Voice"
        )
