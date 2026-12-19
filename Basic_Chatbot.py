import tkinter as tk
from tkinter import scrolledtext

def get_response(user_input):
    user_input= user_input.lower()
    
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hello! How can I help you today?"
    
    elif "cya" in user_input or "goodbye" in user_input or "bye" in user_input:
        return "Goodbye! Have a great day!"
    
    elif "how are you" in user_input:
        return "I am just a bot. But to answer your quesiton I am doing great!"
    
    elif "who are you" in user_input:
        return "I am a simple chatbot created in Python."
    
    else: 
        return "Sorry, I did not understand what you said"
    
def send():
    user_input = entry.get()
    chat_window.config(state=tk.NORMAL)
    chat_window.insert(tk.END, "You: " + user_input + "\n")
    entry.delete(0,tk.END)
    
    response = get_response(user_input)
    chat_window.insert(tk.END, "Bot: "+ response + "\n")
    chat_window.config(state=tk.DISABLED)
    chat_window.yview(tk.END)

window = tk.Tk()
window.title("Chatbot")
window.geometry("500x500")
window.resizable(False, False)


chat_window = scrolledtext.ScrolledText(window, wrap = tk.WORD)
chat_window.config(state=tk.DISABLED)
chat_window.pack(pady=10, padx = 10, fill=tk.BOTH, expand=True)


entry= tk.Entry(window, font=("Arial",14))
entry.pack(pady=10, padx = 10, fill=tk.X)
entry.focus()

send_button = tk.Button(window, text="Send", font=("Arial",12),bg ="blue", fg = "white", command = send)
send_button.pack(pady=5)

window.mainloop()
