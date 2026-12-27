import librosa
import soundfile as sf
from gtts import gTTS
import os
from pydub import AudioSegment
import tkinter as tk
from tkinter import ttk

def audioreset(input_file='output.wav', output_file='cyn_voice_stuttered.wav'):
    # Загрузка аудиофайла
    y, sr = librosa.load(input_file, sr=None)

    # Параметры для Cyn
    n_steps = 2  # Сдвиг на 1 полутон вверх
    bins_per_octave = 12  # Стандартное количество бинов на октаву
    window = 'hann'  # Тип окна
    res_type = 'kaiser_best'  # Метод ресэмплинга

    # Применение pitch shift
    y_shifted = librosa.effects.pitch_shift(y, sr=sr, n_steps=n_steps, bins_per_octave=bins_per_octave, window=window, res_type=res_type)

    # Сохранение результата
    sf.write('cyn_voice.wav', y_shifted, sr)

    # Загрузка аудиофайла с использованием pydub
    audio = AudioSegment.from_wav('cyn_voice.wav')

    os.startfile('cyn_voice.wav')


def tts(text_var):
    text = text_var.get()
    tts = gTTS(text=text, lang='ru')
    tts.save("output.wav")
    audioreset()

# Создание окна
window = tk.Tk()
window.title('cyn tts')
window.geometry('600x400')
window.configure(bg='black')

# Настройка стиля кнопки
button_style = ttk.Style()
button_style.theme_use('alt')
button_style.configure(
    'TButton', 
    foreground='yellow',  # Цвет текста
    background='black',  # Цвет фона
    font=('Helvetica', 20, 'bold'),  # Шрифт
    padding=(10)  # Отступы вокруг текста
)  
button_style.theme_use('alt')

# Создание переменной StringVar
text = tk.StringVar()

# Создание Entry связанного с text
userText = ttk.Entry(window, textvariable=text)
userText.pack(pady=10)

# Создание кнопки с применением стиля
btGovorit = ttk.Button(window, text='говорить', command=lambda: tts(text))
btGovorit.pack(pady=20)


# Запуск главного цикла окна
window.mainloop()