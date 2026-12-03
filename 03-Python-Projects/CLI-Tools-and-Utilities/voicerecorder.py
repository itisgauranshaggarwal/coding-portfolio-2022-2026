import tkinter as tk
from tkinter import font
import pyaudio
import wave
import threading

class VoiceRecorder:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice Recorder")
        self.root.geometry("300x300")
        self.root.configure(bg="#1e1e2f")
        self.is_recording = False

        # Custom font
        self.button_font = font.Font(family="Helvetica", size=14, weight="bold")

        # Status Label
        self.status_label = tk.Label(root, text="Press to start recording", font=self.button_font, bg="#1e1e2f", fg="#a6a6a6")
        self.status_label.pack(pady=30)

        # Toggle Button
        self.record_button = tk.Button(root, text="●", font=self.button_font, command=self.toggle_recording,
                                       bg="#4CAF50", fg="white", activebackground="#66bb6a", relief="flat",
                                       width=4, height=2, bd=0)
        self.record_button.pack(pady=20)
        self.record_button.config(font=("Helvetica", 40))  # Adjust font size for a larger circular button

        # Audio settings
        self.chunk = 1024
        self.format = pyaudio.paInt16
        self.channels = 1
        self.rate = 44100
        self.frames = []

    def toggle_recording(self):
        if not self.is_recording:
            self.start_recording()
        else:
            self.stop_recording()

    def start_recording(self):
        self.is_recording = True
        self.status_label.config(text="Recording... Press to stop", fg="#ff6666")
        self.record_button.config(bg="#f44336")  # Change button to red
        
        # Initialize audio recording in a new thread
        self.audio_interface = pyaudio.PyAudio()
        self.stream = self.audio_interface.open(format=self.format, channels=self.channels,
                                                rate=self.rate, input=True,
                                                frames_per_buffer=self.chunk)
        self.frames = []
        threading.Thread(target=self.record).start()

    def record(self):
        while self.is_recording:
            data = self.stream.read(self.chunk)
            self.frames.append(data)

    def stop_recording(self):
        self.is_recording = False
        self.status_label.config(text="Recording saved as 'recording.wav'", fg="#a6a6a6")
        self.record_button.config(bg="#4CAF50")  # Change button back to green
        
        # Stop and close the audio stream
        self.stream.stop_stream()
        self.stream.close()
        self.audio_interface.terminate()

        # Save the recording
        self.save_recording()

    def save_recording(self):
        file_name = "recording.wav"
        wf = wave.open(file_name, 'wb')
        wf.setnchannels(self.channels)
        wf.setsampwidth(self.audio_interface.get_sample_size(self.format))
        wf.setframerate(self.rate)
        wf.writeframes(b''.join(self.frames))
        wf.close()
        print(f"Recording saved as {file_name}")

# Main loop
root = tk.Tk()
app = VoiceRecorder(root)
root.mainloop()
