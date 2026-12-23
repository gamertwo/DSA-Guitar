
"""
GuitarHeroLite.py

Digital Guitar Simulator

Generates guitar sounds using the GuitarString class.

Students can choose between two audio output methods:

1. PyAudio: Plays the sound directly.
   Installation: pip install pyaudio

2. WAV: Saves the sound as a WAV file.
   Uses Python's built-in modules; no installation required.

The implemented Data Structure must be written separately
in DataStructure.py.
"""

import struct
import wave
import os

from GuitarString import GuitarString

SAMPLE_RATE = 44100
DURATION = 2

NOTES = {
    "a": 440.00,
    "s": 493.88,
    "d": 523.25,
    "f": 587.33,
    "g": 659.25,
    "h": 698.46,
    "j": 783.99,
    "k": 880.00
}


def generate_audio(guitar):

    audio_data = bytearray()

    for _ in range(SAMPLE_RATE * DURATION):

        guitar.tic()

        value = guitar.sample()

        value = max(-1.0, min(1.0, value))

        audio_data.extend(
            struct.pack("<h", int(value * 32767))
        )

    return bytes(audio_data)


def play_audio(audio_data):

    import pyaudio

    audio = pyaudio.PyAudio()

    stream = audio.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=SAMPLE_RATE,
        output=True
    )

    try:
        stream.write(audio_data)

    finally:
        stream.stop_stream()
        stream.close()
        audio.terminate()


def save_audio(audio_data, key):

    folder = os.path.dirname(os.path.abspath(__file__))

    filename = os.path.join(
        folder, "guitar_" + key + ".wav"
    )

    with wave.open(filename, "wb") as audio_file:

        audio_file.setnchannels(1)
        audio_file.setsampwidth(2)
        audio_file.setframerate(SAMPLE_RATE)

        audio_file.writeframes(audio_data)

    print("WAV file saved successfully!")
    print("File location:", filename)


def main():

    strings = {
        key: GuitarString(frequency)
        for key, frequency in NOTES.items()
    }

    print("\nDigital Guitar Simulator")
    print("------------------------")
    print("Select audio output method:")
    print("1. Play sound using PyAudio")
    print("2. Generate and save WAV file")

    choice = input("Enter your choice (1 or 2): ").strip()

    if choice not in ("1", "2"):
        print("Invalid choice. Exiting program.")
        return

    if choice == "1":
        try:
            import pyaudio
        except ImportError:
            print("\nPyAudio is not installed.")
            print("Install it using: pip install pyaudio")
            return

    print("\nAvailable notes: A, S, D, F, G, H, J, K")
    print("Enter Q to quit.")

    while True:

        key = input("\nSelect a note: ").strip().lower()

        if key == "q":
            print("Exiting Guitar Simulator.")
            break

        if key not in strings:
            print("Invalid key. Please select a valid note.")
            continue

        guitar = strings[key]

        guitar.pluck()

        audio_data = generate_audio(guitar)

        if choice == "1":

            play_audio(audio_data)

        else:

            save_audio(audio_data, key)


if __name__ == "__main__":
    main()
