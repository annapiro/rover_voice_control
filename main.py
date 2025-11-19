import json
from datetime import datetime
import speech_recognition as sr

class VoiceController:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.mic = sr.Microphone()
        self.commands = {
            "forward": "MOVE_FWD",
            "back": "MOVE_BWD",
            "backward": "MOVE_BWD",
            "stop": "STOP"
        }
        self.log_file = "log/command_history.txt"

    def listen(self) -> dict:
        """Capture and recognize audio from the mic."""
        with self.mic as source:
            audio = self.recognizer.listen(source)
        result = self.recognizer.recognize_vosk(audio)
        return json.loads(result)

    def parse_command(self, stt: str) -> str | None:
        """Map speech-to-text input to rover command."""
        for keyword, command in self.commands.items():
            if keyword in stt:
                return command
        else:
            return None

    def log_command(self, stt: str, command: str):
        """Log received commands to file"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_file, "a") as f:
            f.write(f"[{timestamp}] '{stt}' -> {command}\n")

    def send_to_rover(self, command):
        """Placeholder for communication with rover."""
        print(f"Input to rover: {command}")

    def run(self):
        """Main control loop."""
        print("Voice recognition active.")

        while True:
            try:
                result = self.listen()
                stt = result['text'].lower()
                command = self.parse_command(stt)
                # valid command received
                if command:
                    self.log_command(stt, command)
                    self.send_to_rover(command)
                # not recognized
                else:
                    print("Command not recognized")

            except Exception as e:
                print(e)

def main():
    controller = VoiceController()
    controller.run()


if __name__ == "__main__":
    main()
