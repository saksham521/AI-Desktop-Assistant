# -------------------- Imports --------------------
import tkinter
import pyttsx3
import pywin32_system32
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser as wb
import os
import random
import pyautogui
import requests
import pyjokes
import psutil
import smtplib
import PyPDF2
from geopy.geocoders import Nominatim
import time

# -------------------- Initialization --------------------

class SiriGUI:
    def __init__(self):
        self.root = tkinter.Tk()
        self.root.title("Siri Desktop Assistant - Advanced AI")
        self.root.geometry("900x600")
        self.root.configure(bg="#181A20")
        self.root.resizable(True, True)

        # Sidebar for quick actions
        sidebar = tkinter.Frame(self.root, bg="#23272A", width=120)
        sidebar.pack(side="left", fill="y")
        self.add_sidebar_buttons(sidebar)

        # Main area
        main_frame = tkinter.Frame(self.root, bg="#181A20")
        main_frame.pack(side="right", expand=True, fill="both")

        # Header
        header = tkinter.Label(main_frame, text="Siri Desktop Assistant", font=("Segoe UI", 22, "bold"), bg="#7289DA", fg="white", pady=16)
        header.pack(fill="x")

        # Chat area with avatars
        chat_frame = tkinter.Frame(main_frame, bg="#181A20")
        chat_frame.pack(expand=True, fill="both")
        self.text_area = tkinter.Text(chat_frame, wrap="word", font=("Segoe UI", 14), bg="#23272A", fg="#FFFFFF", insertbackground="#FFFFFF", borderwidth=0, padx=10, pady=10)
        self.text_area.pack(side="left", expand=True, fill="both")
        scrollbar = tkinter.Scrollbar(chat_frame, command=self.text_area.yview)
        scrollbar.pack(side="right", fill="y")
        self.text_area.config(yscrollcommand=scrollbar.set)

        # Status bar
        self.status_var = tkinter.StringVar()
        self.status_var.set("Ready to assist!")
        status_bar = tkinter.Label(main_frame, textvariable=self.status_var, font=("Segoe UI", 11), bg="#99AAB5", fg="black")
        status_bar.pack(fill="x", side="bottom")

        # Spinner for processing
        self.spinner_var = tkinter.StringVar()
        self.spinner_label = tkinter.Label(main_frame, textvariable=self.spinner_var, font=("Segoe UI", 16), bg="#181A20", fg="#7289DA")
        self.spinner_label.pack()
        self.hide_spinner()

        self.engine = pyttsx3.init()
        self.last_response = ""
        self.text_area.insert("end", "🟢 Siri is ready! Just speak your command.\n", "siri")
        self.text_area.tag_config("user", foreground="#43B581", font=("Segoe UI", 14, "bold"))
        self.text_area.tag_config("siri", foreground="#7289DA", font=("Segoe UI", 14, "italic"))
        self.text_area.tag_config("avatar_user", foreground="#43B581", font=("Segoe UI", 18, "bold"))
        self.text_area.tag_config("avatar_siri", foreground="#7289DA", font=("Segoe UI", 18, "bold"))
        self.auto_listen_interval = 1200  # milliseconds, balanced for performance
        self.root.after(self.auto_listen_interval, self.auto_listen)

    def add_sidebar_buttons(self, sidebar):
        buttons = [
            ("Weather", lambda: self.process_command("weather")),
            ("Joke", lambda: self.process_command("tell me a joke")),
            ("System Info", lambda: self.process_command("system info")),
            ("News", lambda: self.process_command("news")),
            ("Screenshot", lambda: self.process_command("screenshot")),
            ("Notepad", lambda: self.process_command("open notepad")),
            ("Calculator", lambda: self.process_command("open calculator")),
            ("File Explorer", lambda: self.process_command("open explorer")),
            ("Camera", lambda: self.process_command("open camera")),
            ("Take Note", lambda: self.process_command("take note")),
        ]
        for text, cmd in buttons:
            btn = tkinter.Button(sidebar, text=text, font=("Segoe UI", 11), bg="#7289DA", fg="white", relief="flat", command=cmd)
            btn.pack(fill="x", pady=8, padx=8)

    def show_spinner(self, msg="Processing..."):
        self.spinner_var.set(msg + " ⏳")
        self.spinner_label.pack()

    def hide_spinner(self):
        self.spinner_var.set("")
        self.spinner_label.pack_forget()

    def auto_listen(self):
        self.listen_command()
        self.root.after(self.auto_listen_interval, self.auto_listen)

    def speak(self, audio):
        self.hide_spinner()
        self.engine.say(audio)
        self.engine.runAndWait()
        self.text_area.insert("end", "🤖 ", "avatar_siri")
        self.text_area.insert("end", f"Siri: {audio}\n", "siri")
        self.text_area.see("end")
        self.status_var.set(audio)

    def listen_command(self):
        self.show_spinner("Listening...")
        query = takecommand()
        self.hide_spinner()
        self.text_area.insert("end", "🧑 ", "avatar_user")
        self.text_area.insert("end", f"You: {query}\n", "user")
        self.text_area.see("end")
        self.status_var.set("Processing command...")
        self.show_spinner()
        # Remove wake word requirement: process any command directly
        self.process_command(query)

    def process_command(self, query):
        import threading
        def quick_speak(msg):
            threading.Thread(target=self.speak, args=(msg,), daemon=True).start()
        self.show_spinner()
        if "time" in query:
            Time = datetime.datetime.now().strftime("%I:%M:%S")
            quick_speak("the current time is")
            quick_speak(Time)
            self.text_area.insert("end", f"The current time is {Time}\n")
            self.last_response = "The current time is announced."
        elif "date" in query:
            day = int(datetime.datetime.now().day)
            month = int(datetime.datetime.now().month)
            year = int(datetime.datetime.now().year)
            quick_speak("the current date is")
            quick_speak(str(day))
            quick_speak(str(month))
            quick_speak(str(year))
            self.text_area.insert("end", f"The current date is {day}/{month}/{year}\n")
            self.last_response = "The current date is announced."
        elif "who are you" in query:
            msg = "I'm Siri created by Mr. Saksham and I'm a desktop voice assistant."
            self.speak(msg)
            self.last_response = msg
        elif "how are you" in query:
            msg = "I'm fine, What about you?"
            self.speak(msg)
            self.last_response = msg
        elif "fine" in query:
            msg = "Glad to hear that"
            self.speak(msg)
            self.last_response = msg
        elif "good" in query:
            msg = "Glad to hear that."
            self.speak(msg)
            self.last_response = msg
        elif "wikipedia" in query:
            try:
                self.speak("Ok wait, I'm searching...")
                q = query.replace("wikipedia","")
                result = wikipedia.summary(q, sentences=2)
                self.text_area.insert("end", result+"\n")
                self.speak(result)
                self.last_response = result
            except:
                msg = "Can't find this page, please ask something else"
                self.speak(msg)
                self.last_response = msg
        elif "open youtube" in query:
            threading.Thread(target=wb.open, args=("youtube.com",), daemon=True).start()
            msg = "Opening YouTube."
            quick_speak(msg)
            self.last_response = msg
        elif "open google" in query:
            threading.Thread(target=wb.open, args=("google.com",), daemon=True).start()
            msg = "Opening Google."
            quick_speak(msg)
            self.last_response = msg
        elif "open stack overflow" in query:
            threading.Thread(target=wb.open, args=("stackoverflow.com",), daemon=True).start()
            msg = "Opening Stack Overflow."
            quick_speak(msg)
            self.last_response = msg
        elif "play music" in query:
            quick_speak("Which song should I play on Spotify?")
            song_name = takecommand()
            url = f"https://open.spotify.com/search/{song_name.replace(' ', '%20')}"
            threading.Thread(target=wb.open_new_tab, args=(url,), daemon=True).start()
            msg = f"Opening Spotify and searching for {song_name}."
            quick_speak(msg)
            self.last_response = msg
        elif "play" in query and "on spotify" in query:
            quick_speak("Please say or paste the Spotify track link.")
            track_link = takecommand()
            threading.Thread(target=wb.open_new_tab, args=(track_link,), daemon=True).start()
            msg = f"Opening Spotify and playing the track: {track_link}"
            quick_speak(msg)
            self.last_response = msg
        elif "open my spotify playlist" in query:
            url = "https://open.spotify.com/collection/playlists"
            threading.Thread(target=wb.open_new_tab, args=(url,), daemon=True).start()
            msg = "Opening your Spotify playlists."
            quick_speak(msg)
            self.last_response = msg
        elif "search artist" in query and "on spotify" in query:
            quick_speak("Which artist should I search on Spotify?")
            artist_name = takecommand()
            url = f"https://open.spotify.com/search/{artist_name.replace(' ', '%20')}"
            threading.Thread(target=wb.open_new_tab, args=(url,), daemon=True).start()
            msg = f"Searching for artist {artist_name} on Spotify."
            quick_speak(msg)
            self.last_response = msg
        elif "search album" in query and "on spotify" in query:
            quick_speak("Which album should I search on Spotify?")
            album_name = takecommand()
            url = f"https://open.spotify.com/search/{album_name.replace(' ', '%20')}"
            threading.Thread(target=wb.open_new_tab, args=(url,), daemon=True).start()
            msg = f"Searching for album {album_name} on Spotify."
            quick_speak(msg)
            self.last_response = msg
        elif "open chrome" in query:
            # Try both default and x86 paths for Chrome
            chrome_paths = [
                r"C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
                r"C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"
            ]
            chromePath = None
            for path in chrome_paths:
                if os.path.exists(path):
                    chromePath = path
                    break
            if chromePath:
                threading.Thread(target=os.startfile, args=(chromePath,), daemon=True).start()
                msg = "Opening Google Chrome."
                quick_speak(msg)
                self.last_response = msg
            else:
                msg = "Google Chrome is not installed in the default location."
                quick_speak(msg)
                self.last_response = msg
        elif "search on chrome" in query:
            try:
                quick_speak("What should I search?")
                search = takecommand()
                url = f"https://www.google.com/search?q={search.replace(' ', '+')}"
                threading.Thread(target=wb.open_new_tab, args=(url,), daemon=True).start()
                msg = f"Searching for: {search} on Chrome."
                quick_speak(msg)
                self.last_response = msg
            except Exception as e:
                msg = "Can't open now, please try again later."
                quick_speak(msg)
                self.last_response = msg
        elif "tell me a joke" in query or "joke" in query:
            joke = pyjokes.get_joke()
            self.speak(joke)
            self.speak("Would you like to hear another joke?")
            self.last_response = "Joke told. Asked for another."
        elif "yes" in query and self.last_response == "Joke told. Asked for another.":
            joke = pyjokes.get_joke()
            self.speak(joke)
            self.speak("Hope you enjoyed it!")
            self.last_response = "Another joke told."
        elif "weather" in query:
            self.speak("Which city?")
            city = takecommand()
            get_weather(city)
            self.last_response = f"Weather for {city} announced."
        elif "open notepad" in query:
            open_app("notepad")
            self.last_response = "Notepad opened."
        elif "open calculator" in query:
            open_app("calculator")
            self.last_response = "Calculator opened."
        elif "system info" in query or "cpu" in query or "battery" in query:
            system_info()
            self.last_response = "System info announced."
        elif "news" in query or "headlines" in query:
            get_news()
            self.last_response = "News headlines announced."
        elif "location" in query:
            get_location()
            self.last_response = "Location announced."
        elif "read pdf" in query:
            self.speak("Please say the file path.")
            file_path = takecommand()
            read_pdf(file_path)
            self.last_response = f"Read PDF: {file_path}"
        elif "send email" in query:
            self.speak("Please say the recipient's email address.")
            to = takecommand()
            self.speak("What is the subject?")
            subject = takecommand()
            self.speak("What should I say?")
            body = takecommand()
            send_email(to, subject, body)
            self.last_response = "Email sent."
        elif "set timer" in query or "set alarm" in query:
            self.speak("For how many seconds?")
            seconds_str = takecommand()
            try:
                seconds = int(seconds_str)
                set_timer(seconds)
                self.last_response = f"Timer set for {seconds} seconds."
            except ValueError:
                msg = "Please say a valid number of seconds."
                self.speak(msg)
                self.last_response = msg
        elif "remember that" in query:
            self.speak("What should I remember")
            data = takecommand()
            msg = "You said me to remember that " + data
            self.speak(msg)
            # Store notes in user's Documents folder
            notes_path = os.path.join(os.path.expanduser("~"), "Documents", "siri_data.txt")
            os.makedirs(os.path.dirname(notes_path), exist_ok=True)
            with open(notes_path, "a", encoding="utf-8") as remember:
                remember.write(data + "\n")
            self.last_response = msg
        elif "do you remember anything" in query:
            notes_path = os.path.join(os.path.expanduser("~"), "Documents", "siri_data.txt")
            try:
                with open(notes_path, "r", encoding="utf-8") as remember:
                    notes = remember.readlines()
                    if notes:
                        self.speak("You asked me to remember the following:")
                        for note in notes:
                            self.speak(note.strip())
                        self.last_response = "Notes recalled."
                    else:
                        msg = "You haven't asked me to remember anything yet."
                        self.speak(msg)
                        self.last_response = msg
            except FileNotFoundError:
                msg = "No notes found."
                self.speak(msg)
                self.last_response = msg
        elif "screenshot" in query:
            screenshot()
            msg = "I've taken screenshot, please check it."
            self.speak(msg)
            self.last_response = msg
        elif "repeat" in query:
            if self.last_response:
                self.speak(self.last_response)
            else:
                self.speak("I have nothing to repeat yet.")
        elif "offline" in query or "off" in query:
            self.speak("Going offline. Goodbye!")
            self.root.quit()
        # Removed lock screen, shutdown, and restart features for safety
        elif "open explorer" in query or "file explorer" in query:
            open_explorer()
            msg = "Opening File Explorer."
            self.speak(msg)
            self.last_response = msg
        elif "open camera" in query:
            open_camera()
            msg = "Opening Camera app."
            self.speak(msg)
            self.last_response = msg
        elif "take note" in query or "note this" in query:
            take_note()
            self.last_response = "Note saved."
        else:
            msg = "Sorry, I didn't understand that. Can you please repeat or try another command?"
            self.speak(msg)
            self.last_response = msg

    def run(self):
        self.root.mainloop()

jarvis_app = SiriGUI()

# -------------------- Core Functions --------------------
def speak(audio):
    pass  # Now handled by JarvisGUI.speak()

def takecommand():
    r = sr.Recognizer()
    max_attempts = 1  # Only one attempt for speed
    for attempt in range(max_attempts):
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 0.5  # Slightly longer pause for user
            r.non_speaking_duration = 0.4  # Match pause threshold
            r.energy_threshold = 400  # Lower threshold for quicker response
            r.adjust_for_ambient_noise(source, duration=0.5)  # Slightly longer ambient adjustment
            try:
                # Set timeout and phrase_time_limit to 5 seconds for quicker command input
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
            except Exception as e:
                print("Didn't hear anything. Retrying...")
                speak("I didn't hear you. Please try again.")
                continue
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(query)
            return query
        except sr.UnknownValueError:
            print("Could not understand audio")
            speak("Sorry, I could not understand. Please speak clearly.")
        except sr.RequestError as e:
            print(f"Recognition error: {e}")
            speak("Sorry, there was a problem with the speech service.")
            break
        except Exception as e:
            print(e)
            speak("Please say that again")
    return "Try Again"

# -------------------- Utility Features --------------------
def time():
    Time = datetime.datetime.now().strftime("%I:%M:%S")
    speak("the current time is")
    speak(Time)
    print("The current time is ", Time)

def date():
    day = int(datetime.datetime.now().day)
    month = int(datetime.datetime.now().month)
    year = int(datetime.datetime.now().year)
    speak("the current date is")
    speak(day)
    speak(month)
    speak(year)
    print("The current date is " + str(day) + "/" + str(month) + "/" + str(year))

def wishme():
    print("Welcome back")
    speak("Welcome back")
    hour = datetime.datetime.now().hour
    if hour >= 4 and hour < 12:
        speak("Good Morning")
        print("Good Morning")
    elif hour >= 12 and hour < 16:
        speak("Good Afternoon")
        print("Good Afternoon")
    elif hour >= 16 and hour < 24:
        speak("Good Evening.")
        print("Good Evening.")
    else:
        speak("Good Night, See You Tommorrow")
    speak("Siri at your service, please tell me how may I help you.")
    print("Siri at your service, please tell me how may I help you.")

def screenshot():
    img = pyautogui.screenshot()
    # Save screenshot to user's Pictures folder with timestamp
    from datetime import datetime
    pictures_dir = os.path.join(os.path.expanduser("~"), "Pictures")
    if not os.path.exists(pictures_dir):
        os.makedirs(pictures_dir)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    img_path = os.path.join(pictures_dir, f"screenshot_{timestamp}.png")
    img.save(img_path)

# -------------------- Advanced Features --------------------
def tell_joke():
    joke = pyjokes.get_joke()
    speak(joke)
    print(joke)

def get_weather(city):
    # Open Google search for weather in the city
    import webbrowser
    url = f"https://www.google.com/search?q=weather+in+{city.replace(' ', '+')}"
    speak(f"Showing weather for {city} on Google.")
    webbrowser.open_new_tab(url)
    print(f"Opened weather search for {city}.")

def open_app(app_name):
    import subprocess
    apps = {
        "notepad": r"C:\\Windows\\System32\\notepad.exe",
        "calculator": r"C:\\Windows\\System32\\calc.exe"
    }
    if app_name in apps:
        try:
            subprocess.Popen([apps[app_name]])
            speak(f"Opening {app_name}")
            print(f"Opening {app_name}")
        except Exception as e:
            speak(f"Failed to open {app_name}.")
            print(f"Failed to open {app_name}: {e}")
    else:
        speak("Application not found.")
        print("Application not found.")

def system_info():
    cpu = psutil.cpu_percent()
    battery = psutil.sensors_battery()
    speak(f"CPU usage is {cpu} percent.")
    print(f"CPU usage: {cpu}%")
    if battery:
        speak(f"Battery is at {battery.percent} percent.")
        print(f"Battery: {battery.percent}%")
    else:
        speak("Battery information not available.")
        print("Battery information not available.")

def get_news():
    # Open Google search for latest news
    import webbrowser
    url = "https://www.google.com/search?q=latest+news+headlines"
    speak("Showing latest news headlines on Google.")
    webbrowser.open_new_tab(url)
    print("Opened news search.")

def get_location():
    try:
        ip_req = requests.get('https://ipinfo.io/')
        ip_data = ip_req.json()
        loc = ip_data['loc'].split(',')
        geolocator = Nominatim(user_agent="geoapiExercises")
        location = geolocator.reverse(f"{loc[0]}, {loc[1]}")
        speak(f"You are at {location.address}")
        print(f"Location: {location.address}")
    except Exception as e:
        speak("Unable to get location.")
        print("Unable to get location.")

def read_pdf(file_path):
    try:
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            speak(text[:500])  # Read first 500 chars
            print(text[:500])
    except Exception as e:
        speak("Unable to read PDF.")
        print("Unable to read PDF.")

def send_email(to, subject, body):
    try:
        sender = "your_email@gmail.com"  # Replace with your email
        password = "your_password"       # Replace with your password
        message = f"Subject: {subject}\n\n{body}"
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, to, message)
        server.quit()
        speak("Email sent successfully.")
        print("Email sent successfully.")
    except Exception as e:
        speak("Unable to send email.")
        print("Unable to send email.")

def set_timer(seconds):
    speak(f"Timer set for {seconds} seconds.")
    print(f"Timer set for {seconds} seconds.")
    # Use a non-blocking timer for speed
    import threading
    def timer_done():
        speak("Time's up!")
        print("Time's up!")
    threading.Timer(seconds, timer_done).start()
    speak("Time's up!")
    print("Time's up!")




def open_explorer():
    """Open Windows File Explorer."""
    os.system("explorer")

def open_camera():
    """Open the default camera app (Windows 10+)."""
    import subprocess
    try:
        subprocess.Popen(["start", "microsoft.windows.camera:"], shell=True)
    except Exception as e:
        speak("Unable to open camera.")
        print("Unable to open camera.", e)

def take_note():
    """Prompt user for a note and save it to notes.txt in Documents."""
    speak("What would you like me to note?")
    note = takecommand()
    notes_path = os.path.join(os.path.expanduser("~"), "Documents", "siri_notes.txt")
    os.makedirs(os.path.dirname(notes_path), exist_ok=True)
    with open(notes_path, "a", encoding="utf-8") as f:
        f.write(note + "\n")
    speak("Note saved.")
    print("Note saved.")


if __name__ == "__main__":

    jarvis_app.run()
