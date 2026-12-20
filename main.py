import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import deepl
import random
import time

duracion = 5
sample_rate = 44100
puntaje = 0
errores = 0
max_errores = 5

palabras_por_nivel = {
      "facil": ["gato", "perro", "manzana", "leche", "sol"],
     "medio": ["platano", "escuela", "amigo", "ventana", "amarillo"],
     "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion"]
}
print("Bienvenido a nuestro juego de pronunciacion!")
nivel = input("En que nivel quieres jugar: facil/medio/dificil").lower()

while nivel not in palabras_por_nivel:
    print("Nivel no encontrado, intenta nuevamente!")
    nivel = input("En que nivel quieres jugar: facil/medio/dificil").lower()

word_list = palabras_por_nivel[nivel]
random.shuffle(word_list)
print("Veras una palabra en español, intenta pronunciar su traduccion al ingles!")
time.sleep(2)

for word in word_list:
    print(f"Tu palabra es:{word}")
    print("Puedes comenzar a hablar...🎤")
    recording = sd.rec(int(duracion * sample_rate), samplerate=sample_rate, channels=1,dtype="int16")
    sd.wait()
    wav.write("resultado.wav", sample_rate, recording)
    print("Grabación completa, ahora reconociendo!")
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile("resultado.wav") as source:
            audio = recognizer.record(source)
            text = recognizer.recognize_google(audio, language="es-ES").lower()
            print("Tu has dicho:", text)
            client = deepl.DeepLClient("35870bce-545f-4ac7-9aca-258b24149803:fx")
            result = client.translate_text(word, target_lang="EN-US").text.lower().strip(".")
            if text == result:
                puntaje += 1
                print("Correcto, has consegido 1 punto!")
            else:
                errores += 1 
                print("No lo has hecho bien, la palabra era:", result)
                print(f"Errores {errores} / {max_errores}")
            if errores > max_errores:
                print("Juego terminado, has cometido 5 errores.")
                break
    except sr.UnknownValueError:
        print("No te escuchamos muy bien!")
    except sr.RequestError as e:
        print(f"Error en el servicio de {e}")
print(f"Felicidades, tu puntaje es: {puntaje}")
