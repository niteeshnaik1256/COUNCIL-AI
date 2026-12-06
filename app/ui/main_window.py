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


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Council AI")
        self.setMinimumSize(1100, 750)

        self.setup_ui()

    def setup_ui(self):

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main horizontal layout
        main_layout = QHBoxLayout(central_widget)

        # Create sidebar
        sidebar = self.create_sidebar()

        # Create main content
        content = self.create_main_content()

        # Add widgets to layout
        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

        # Sidebar width
        sidebar.setFixedWidth(230)

    def create_sidebar(self):

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")

        sidebar_layout = QVBoxLayout(sidebar)

        # Application title
        title = QLabel("◈ COUNCIL AI")
        title.setObjectName("app_title")

        # Navigation buttons
        dashboard_button = QPushButton("Dashboard")
        new_room_button = QPushButton("+ New Conference")
        history_button = QPushButton("History")
        settings_button = QPushButton("Settings")

        # Add widgets
        sidebar_layout.addWidget(title)
        sidebar_layout.addSpacing(30)

        sidebar_layout.addWidget(new_room_button)
        sidebar_layout.addWidget(dashboard_button)
        sidebar_layout.addWidget(history_button)

        sidebar_layout.addStretch()

        sidebar_layout.addWidget(settings_button)

        return sidebar

    def create_main_content(self):

        content = QWidget()

        content_layout = QVBoxLayout(content)

        # Header
        header = QLabel("AI Conference Room")
        header.setObjectName("page_title")

        subtitle = QLabel(
            "Bring multiple AI assistants together."
        )

        # Participants
        participants_title = QLabel("Participants")

        participants_layout = QHBoxLayout()

        chatgpt_card = self.create_participant_card(
            "ChatGPT",
            "OpenAI",
            "Not connected"
        )

        claude_card = self.create_participant_card(
            "Claude",
            "Anthropic",
            "Not connected"
        )

        gemini_card = self.create_participant_card(
            "Gemini",
            "Google",
            "Not connected"
        )

        participants_layout.addWidget(chatgpt_card)
        participants_layout.addWidget(claude_card)
        participants_layout.addWidget(gemini_card)

        # Conversation
        conversation_title = QLabel("Conversation")

        conversation = QTextEdit()
        conversation.setReadOnly(True)
        conversation.setPlaceholderText(
            "Your conference conversation will appear here..."
        )

        # Input area
        input_layout = QHBoxLayout()

        message_input = QLineEdit()
        message_input.setPlaceholderText(
            "Ask something to the AI council..."
        )

        send_button = QPushButton("Send")

        input_layout.addWidget(message_input)
        input_layout.addWidget(send_button)

        # Conference controls
        controls_layout = QHBoxLayout()

        start_button = QPushButton("Start Conference")
        start_button.setObjectName("start_button")
        microphone_button = QPushButton("🎙 Voice")
        end_button = QPushButton("End Conference")

        controls_layout.addWidget(start_button)
        controls_layout.addWidget(microphone_button)
        controls_layout.addWidget(end_button)

        # Add everything to main content
        content_layout.addWidget(header)
        content_layout.addWidget(subtitle)

        content_layout.addSpacing(20)

        content_layout.addWidget(participants_title)
        content_layout.addLayout(participants_layout)

        content_layout.addSpacing(20)

        content_layout.addWidget(conversation_title)
        content_layout.addWidget(conversation)

        content_layout.addLayout(input_layout)
        content_layout.addLayout(controls_layout)

        return content

    def create_participant_card(
        self,
        name,
        company,
        status
    ):

        card = QFrame()
        card.setObjectName("participant_card")

        layout = QVBoxLayout(card)

        name_label = QLabel(name)
        name_label.setObjectName("participant_name")

        company_label = QLabel(company)

        status_label = QLabel("● " + status)
        status_label.setObjectName("participant_status")

        layout.addWidget(name_label)
        layout.addWidget(company_label)
        layout.addSpacing(10)
        layout.addWidget(status_label)

        return card