import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

count=0
duration = 5  # секунды записи
sample_rate = 44100
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

print("Это игра  'Произнеси правильно'! Тебе будет выводится слово а ты должен его произнести на английском! Готов? Тогда выбирай уровень сложности!")
slothnost=int(input("1-easy, 2-medium, 3-hard"))
if slothnost == 1:
    for i in range(5):
        slovo=(random.choice(words_by_level["easy"]))
        print(slovo)
        print("Говори...")
        recording = sd.rec(
        int(duration * sample_rate), # длительность записи в сэмплах
        samplerate=sample_rate,      # частота дискретизации
        channels=1,                  # 1 — это моно
        dtype="int16")               # формат аудиоданных
        sd.wait()  # ждём завершения записи

        wav.write("output.wav", sample_rate, recording)
        print("Запись завершена, теперь распознаём...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audio, language="en-EN")
            print("Ты сказал:", text)
            translator = Translator()
            translated = translator.translate(text, dest="en")  # здесь 'en' — это английский
            print("🌍 Перевод..." , translated.text)
            if slovo==translated.text:
                print("Ты сказал всё верно!")
                count=+1
            else:
                print("Это не верное произношение😥")    
        except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
            print("Не удалось распознать речь.")
        except sr.RequestError as e:             # - если нет интернета или API недоступен
            print(f"Ошибка сервиса: {e}")
        
elif slothnost == 2:
    for i in range(5):
        slovo=(random.choice(words_by_level["easy"]))
        print(slovo)
        print("Говори...")
        recording = sd.rec(
        int(duration * sample_rate), # длительность записи в сэмплах
        samplerate=sample_rate,      # частота дискретизации
        channels=1,                  # 1 — это моно
        dtype="int16")               # формат аудиоданных
        sd.wait()  # ждём завершения записи

        wav.write("output.wav", sample_rate, recording)
        print("Запись завершена, теперь распознаём...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audio, language="en-EN")
            print("Ты сказал:", text)
            translator = Translator()
            translated = translator.translate(text, dest="en")  # здесь 'en' — это английский
            print("🌍 Перевод..." , translated.text)
            if slovo==text:
                print("Ты сказал всё верно!")
                count=+1
            else:
                print("Это не верное произношение😥")    
        except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
            print("Не удалось распознать речь.")
        except sr.RequestError as e:             # - если нет интернета или API недоступен
            print(f"Ошибка сервиса: {e}")


        
elif slothnost == 3:
    for i in range(5):
        slovo=(random.choice(words_by_level["easy"]))
        print(slovo)
        print("Говори...")
        recording = sd.rec(
        int(duration * sample_rate), # длительность записи в сэмплах
        samplerate=sample_rate,      # частота дискретизации
        channels=1,                  # 1 — это моно
        dtype="int16")               # формат аудиоданных
        sd.wait()  # ждём завершения записи

        wav.write("output.wav", sample_rate, recording)
        print("Запись завершена, теперь распознаём...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audio, language="en-EN")
            print("Ты сказал:", text)
            translator = Translator()
            translated = translator.translate(text, dest="en")  # здесь 'en' — это английский
            print("🌍 Перевод..." , translated.text)
            if slovo==text:
                print("Ты сказал всё верно!")
                count=+1
            else:
                print("Это не верное произношение😥")    
        except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
            print("Не удалось распознать речь.")
        except sr.RequestError as e:             # - если нет интернета или API недоступен
            print(f"Ошибка сервиса: {e}")