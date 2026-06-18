import webbrowser
from voice.text_to_speech import speak
import musicplaylist

def play_song(command):
    song = command.lower().replace("play", "").strip()

    if song in musicplaylist.music:
        link = musicplaylist.music[song]
        speak(f"Playing {song}")
        webbrowser.open(link)
    else:
        speak("Song not found")

def open_youtube():
    speak("Opening YouTube")
    webbrowser.open("https://www.youtube.com")


def open_github():
    speak("Opening GitHub")
    webbrowser.open("https://github.com")


def open_linkedin():
    speak("Opening LinkedIn")
    webbrowser.open("https://www.linkedin.com")


def open_instagram():
    speak("Opening Instagram")
    webbrowser.open("https://www.instagram.com")


def play_youtube_song():
    speak("Opening YouTube Music")
    webbrowser.open("https://music.youtube.com")



def google_search():
    query = input("What should I search? : ")
    speak(f"Searching for {query}")
    webbrowser.open(
        f"https://www.google.com/search?q={query}"
    )