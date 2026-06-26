import tkinter as tk
from tkinter import filedialog, messagebox
import sounddevice as sd
import numpy as np
import wavio
import threading

class AudioRecorderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Enregistreur Audio Système")
        self.fs = 44100
        self.channels = 2
        self.frames = []
        self.stream = None
        self.is_recording = False

        tk.Label(root, text="Durée max (secondes):").pack(pady=5)
        self.duration_entry = tk.Entry(root)
        self.duration_entry.insert(0, "30")
        self.duration_entry.pack(pady=5)
        
        tk.Label(root, text="Sortie (.wav):").pack(pady=5)
        self.filename_entry = tk.Entry(root)
        self.filename_entry.insert(0, "output.wav")
        self.filename_entry.pack(pady=5)

        tk.Button(root, text="Choisir fichier...", command=self.choose_file).pack(pady=5)
        self.status_label = tk.Label(root, text="Prêt")
        self.status_label.pack(pady=5)

        tk.Button(root, text="Démarrer", command=self.start_recording).pack(pady=5)
        tk.Button(root, text="Arrêter", command=self.stop_recording).pack(pady=5)

    def choose_file(self):
        filename = filedialog.asksaveasfilename(defaultextension=".wav", filetypes=[('WAV files', '*.wav')])
        if filename:
            self.filename_entry.delete(0, tk.END)
            self.filename_entry.insert(0, filename)

    def audio_callback(self, indata, frames, time, status):
        if self.is_recording:
            self.frames.append(indata.copy())
        else:
            raise sd.CallbackAbort  # Arrêter le flux

    def start_recording(self):
        try:
            self.is_recording = True
            self.frames = []
            duration = int(self.duration_entry.get())
            self.status_label.config(text="Enregistrement en cours...")
            self.stream = sd.InputStream(samplerate=self.fs, channels=self.channels, callback=self.audio_callback)
            self.stream.start()
            # Timer : auto-arrêt après [duration] secondes
            self.root.after(duration * 1000, self.stop_recording)
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def stop_recording(self):
        if self.is_recording and self.stream:
            self.is_recording = False
            self.stream.stop()
            self.stream.close()
            self.save_recording()
            self.status_label.config(text="Enregistrement terminé.")

    def save_recording(self):
        if self.frames:
            audio = np.concatenate(self.frames, axis=0)
            filename = self.filename_entry.get()
            wavio.write(filename, audio, self.fs, sampwidth=2)
            messagebox.showinfo("Info", f"Fichier sauvegardé : {filename}")
        else:
            messagebox.showwarning("Avertissement", "Aucune donnée à sauvegarder.")

if __name__ == "__main__":
    root = tk.Tk()
    app = AudioRecorderApp(root)
    root.mainloop()
