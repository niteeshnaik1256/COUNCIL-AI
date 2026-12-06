from PySide6.QtCore import QThread, Signal

from app.agents.ollama_client import OllamaClient


class OllamaWorker(QThread):

    response_received = Signal(str)
    error_occurred = Signal(str)

    def __init__(self, message):
        super().__init__()

        self.message = message

    def run(self):
        try:
            client = OllamaClient()
            response = client.generate_response(self.message)
            self.response_received.emit(response)
        except Exception as error:
            self.error_occurred.emit(str(error))
