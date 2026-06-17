import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
from gtts import gTTS
from playsound import playsound
import os
import tempfile


LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Bengali": "bn",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Urdu": "ur",
    "Tamil": "ta",
    "Telugu": "te",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa"
}


def translate_text():
    try:
        input_data = input_text.get("1.0", tk.END).strip()

        if input_data == "":
            messagebox.showwarning("Warning", "Please enter text to translate.")
            return

        source_language_name = source_lang.get()
        target_language_name = target_lang.get()

        source_code = LANGUAGES[source_language_name]
        target_code = LANGUAGES[target_language_name]

        if source_code == target_code:
            messagebox.showwarning("Warning", "Source and target languages cannot be same.")
            return

        translated = GoogleTranslator(
            source=source_code,
            target=target_code
        ).translate(input_data)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", f"Translation failed.\n\nReason: {e}")


def copy_text():
    translated_data = output_text.get("1.0", tk.END).strip()

    if translated_data == "":
        messagebox.showwarning("Warning", "No translated text to copy.")
        return

    root.clipboard_clear()
    root.clipboard_append(translated_data)
    messagebox.showinfo("Copied", "Translated text copied successfully!")


def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)
    output_text.tag_remove("highlight", "1.0", tk.END)


def highlight_word(word, start_index):
    output_text.tag_remove("highlight", "1.0", tk.END)

    position = output_text.search(word, start_index, stopindex=tk.END)

    if position:
        end_position = f"{position}+{len(word)}c"
        output_text.tag_add("highlight", position, end_position)
        output_text.see(position)
        output_text.update()
        return end_position

    return start_index


def speak_text():
    translated_data = output_text.get("1.0", tk.END).strip()

    if translated_data == "":
        messagebox.showwarning("Warning", "No translated text to speak.")
        return

    try:
        target_language_name = target_lang.get()
        target_code = LANGUAGES[target_language_name]

        if target_code == "zh-CN":
            target_code = "zh"

        words = translated_data.split()

        if len(words) == 0:
            messagebox.showwarning("Warning", "No words found to speak.")
            return

        speak_button.config(state="disabled")
        search_start = "1.0"

        for word in words:
            search_start = highlight_word(word, search_start)

            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_audio:
                audio_file = temp_audio.name

            speech = gTTS(text=word, lang=target_code, slow=False)
            speech.save(audio_file)

            playsound(audio_file)
            os.remove(audio_file)

        output_text.tag_remove("highlight", "1.0", tk.END)
        speak_button.config(state="normal")

    except Exception as e:
        output_text.tag_remove("highlight", "1.0", tk.END)
        speak_button.config(state="normal")
        messagebox.showerror("Error", f"Text-to-speech failed.\n\nReason: {e}")


# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()
root.title("Language Translation Tool")
root.state("zoomed")
root.resizable(True, True)
root.configure(bg="#eaf3ff")


# -----------------------------
# Main Container
# -----------------------------
main_frame = tk.Frame(root, bg="#eaf3ff")
main_frame.pack(fill=tk.BOTH, expand=True)


# -----------------------------
# Header
# -----------------------------
header_frame = tk.Frame(main_frame, bg="#2563eb", height=100)
header_frame.pack(fill=tk.X)

title_label = tk.Label(
    header_frame,
    text="Language Translation Tool",
    font=("Segoe UI", 30, "bold"),
    bg="#2563eb",
    fg="white"
)
title_label.pack(pady=(18, 0))

subtitle_label = tk.Label(
    header_frame,
    text="Translate text easily with copy and speech support",
    font=("Segoe UI", 12),
    bg="#2563eb",
    fg="#dbeafe"
)
subtitle_label.pack(pady=(0, 15))


# -----------------------------
# Card Container
# -----------------------------
card_frame = tk.Frame(
    main_frame,
    bg="white",
    bd=0,
    relief=tk.FLAT
)
card_frame.pack(pady=25, padx=80, fill=tk.BOTH, expand=True)


# -----------------------------
# Input Section
# -----------------------------
input_label = tk.Label(
    card_frame,
    text="Enter Text",
    font=("Segoe UI", 14, "bold"),
    bg="white",
    fg="#111827"
)
input_label.pack(anchor="w", padx=35, pady=(25, 5))


input_box_frame = tk.Frame(card_frame, bg="#d1d5db")
input_box_frame.pack(padx=35, pady=5, fill=tk.X)

input_scrollbar = tk.Scrollbar(input_box_frame)
input_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

input_text = tk.Text(
    input_box_frame,
    height=7,
    font=("Segoe UI", 12),
    wrap=tk.WORD,
    bd=0,
    padx=12,
    pady=12,
    yscrollcommand=input_scrollbar.set
)
input_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

input_scrollbar.config(command=input_text.yview)


# -----------------------------
# Language Selection
# -----------------------------
language_frame = tk.Frame(card_frame, bg="white")
language_frame.pack(pady=20)

source_label = tk.Label(
    language_frame,
    text="Source Language",
    font=("Segoe UI", 12, "bold"),
    bg="white",
    fg="#374151"
)
source_label.grid(row=0, column=0, padx=12)

source_lang = ttk.Combobox(
    language_frame,
    values=list(LANGUAGES.keys()),
    width=22,
    state="readonly",
    font=("Segoe UI", 11)
)
source_lang.grid(row=0, column=1, padx=12, ipady=4)
source_lang.set("Auto Detect")

target_label = tk.Label(
    language_frame,
    text="Target Language",
    font=("Segoe UI", 12, "bold"),
    bg="white",
    fg="#374151"
)
target_label.grid(row=0, column=2, padx=12)

target_lang = ttk.Combobox(
    language_frame,
    values=list(LANGUAGES.keys())[1:],
    width=22,
    state="readonly",
    font=("Segoe UI", 11)
)
target_lang.grid(row=0, column=3, padx=12, ipady=4)
target_lang.set("English")


# -----------------------------
# Button Style Function
# -----------------------------
def create_button(parent, text, command, bg_color):
    return tk.Button(
        parent,
        text=text,
        command=command,
        width=16,
        height=2,
        font=("Segoe UI", 12, "bold"),
        bg=bg_color,
        fg="white",
        activebackground=bg_color,
        activeforeground="white",
        bd=0,
        cursor="hand2"
    )


# -----------------------------
# Buttons
# -----------------------------
button_frame = tk.Frame(card_frame, bg="white")
button_frame.pack(pady=5)

translate_button = create_button(button_frame, "Translate", translate_text, "#16a34a")
translate_button.grid(row=0, column=0, padx=10)

copy_button = create_button(button_frame, "Copy", copy_text, "#0284c7")
copy_button.grid(row=0, column=1, padx=10)

speak_button = create_button(button_frame, "Speak", speak_text, "#f97316")
speak_button.grid(row=0, column=2, padx=10)

clear_button = create_button(button_frame, "Clear", clear_text, "#dc2626")
clear_button.grid(row=0, column=3, padx=10)


# -----------------------------
# Output Section
# -----------------------------
output_label = tk.Label(
    card_frame,
    text="Translated Text",
    font=("Segoe UI", 14, "bold"),
    bg="white",
    fg="#111827"
)
output_label.pack(anchor="w", padx=35, pady=(25, 5))


output_box_frame = tk.Frame(card_frame, bg="#d1d5db")
output_box_frame.pack(padx=35, pady=5, fill=tk.X)

output_scrollbar = tk.Scrollbar(output_box_frame)
output_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

output_text = tk.Text(
    output_box_frame,
    height=7,
    font=("Segoe UI", 12),
    wrap=tk.WORD,
    bd=0,
    padx=12,
    pady=12,
    yscrollcommand=output_scrollbar.set
)
output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

output_scrollbar.config(command=output_text.yview)

output_text.tag_config("highlight", background="#fde047", foreground="black")


# -----------------------------
# Footer
# -----------------------------
footer_label = tk.Label(
    card_frame,
    text="Python | Tkinter | Google Translator | Text-to-Speech",
    font=("Segoe UI", 10),
    bg="white",
    fg="#6b7280"
)
footer_label.pack(pady=15)


root.mainloop()