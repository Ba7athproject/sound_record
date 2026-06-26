# 🎙️ Enregistreur Audio Système

Une application desktop légère de capture audio avec interface graphique (GUI), développée en Python. Elle permet d'enregistrer l'entrée audio du système (microphone ou périphérique d'entrée configuré), de définir une durée maximale d'enregistrement, et de sauvegarder le résultat au format **WAV**.

---

## 📋 Fonctionnalités

- 🎤 **Enregistrement audio en temps réel** via `sounddevice` (flux InputStream)
- ⏱️ **Durée configurable** avec arrêt automatique après le délai défini
- 🛑 **Arrêt manuel** à tout moment via le bouton "Arrêter"
- 💾 **Sauvegarde au format WAV** (16 bits, 44 100 Hz, stéréo)
- 📂 **Sélecteur de fichier graphique** pour choisir l'emplacement de sortie
- 🖥️ **Interface Tkinter** simple et intuitive

---

## 🏗️ Architecture

```
sound_rec/
├── sound_record.py      # Script principal — GUI + logique d'\''enregistrement
└── README.md
```

### Classe principale : `AudioRecorderApp`

| Méthode | Rôle |
|---|---|
| `__init__` | Initialise la fenêtre Tkinter et les paramètres audio (44 100 Hz, 2 canaux) |
| `choose_file` | Ouvre un dialogue de sauvegarde pour sélectionner le fichier de sortie `.wav` |
| `audio_callback` | Callback appelé par `sounddevice` à chaque bloc audio capturé |
| `start_recording` | Démarre le flux d'\''entrée audio et programme l'\''arrêt automatique |
| `stop_recording` | Arrête le flux et déclenche la sauvegarde |
| `save_recording` | Concatène les frames et écrit le fichier WAV via `wavio` |

---

## ⚙️ Paramètres audio

| Paramètre | Valeur |
|---|---|
| Fréquence d'\''échantillonnage | 44 100 Hz |
| Canaux | 2 (stéréo) |
| Profondeur de bits | 16 bits (`sampwidth=2`) |
| Format de sortie | `.wav` |
| Durée par défaut | 30 secondes |

---

## 🔧 Prérequis

- **Python 3.8+**
- Les bibliothèques suivantes :

```bash
pip install sounddevice numpy wavio
```

> `tkinter` est inclus dans la distribution standard de Python. Si absent (Linux) : `sudo apt install python3-tk`

---

## 🚀 Lancement

```bash
python sound_record.py
```

L'\''interface graphique s'\''ouvre immédiatement.

---

## 🖱️ Utilisation

1. **Durée max** — Entrez la durée d'\''enregistrement souhaitée en secondes (défaut : `30`)
2. **Sortie (.wav)** — Tapez le chemin de fichier ou cliquez sur **"Choisir fichier..."**
3. **Démarrer** — Lance l'\''enregistrement ; il s'\''arrête automatiquement à l'\''échéance
4. **Arrêter** — Interrompt l'\''enregistrement manuellement et sauvegarde immédiatement

---

## 📦 Dépendances

| Bibliothèque | Rôle |
|---|---|
| `tkinter` | Interface graphique (GUI) |
| `sounddevice` | Capture audio via PortAudio |
| `numpy` | Concaténation des frames audio en tableau |
| `wavio` | Écriture du fichier WAV à partir d'\''un tableau NumPy |
| `threading` | Importé (disponible pour extensions futures) |

---

## 🛠️ Extensions possibles

- Ajout d'\''un **VU-mètre** en temps réel
- Support du **format MP3** (via `pydub`)
- Sélection du **périphérique d'\''entrée** parmi les dispositifs détectés
- **Lecture de la capture** directement depuis l'\''interface

---

## 👤 Auteur

Projet **Ba7ath** — `sound_rec`

---

## 📄 Licence

Usage interne / privé. Tous droits réservés.
