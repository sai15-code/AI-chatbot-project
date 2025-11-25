import tkinter as tk
from openai import OpenAI # type: ignore

# Initialize OpenAI client
client = OpenAI(api_key="sk-proj-RRY4vnlvvyNBOq02wx00DP_57GNs47meX8hGoYADOk" \
"vqdDYpCLEDf58_BH8nKwqfCXuXE8-iUmT3BlbkFJF_JJkM0jC7CKXG3gTN-SCNMXM3ZX2oJdPbrc" \
"qZLzpw3cz3FIBtYuQwS9kmRW3IKMrOr5LxMegA")

def chat_with_gpt(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

def send():
    user_input = entry.get()
    chat_log.config(state=tk.NORMAL)
    chat_log.insert(tk.END, "You: " + user_input + "\n")
    reply = chat_with_gpt(user_input)
    chat_log.insert(tk.END, "AI: " + reply + "\n")
    chat_log.config(state=tk.DISABLED)
    entry.delete(0, tk.END)

# Set up Tkinter window
window = tk.Tk()
window.title("mini Chatbot")

chat_log = tk.Text(window, state=tk.DISABLED, width=80, height=20, wrap='word')
chat_log.pack(padx=10, pady=10)

entry = tk.Entry(window, width=70)
entry.pack(padx=10, pady=(0, 10), side=tk.LEFT)

send_button = tk.Button(window, text="Send", command=send)
send_button.pack(padx=(0,10), pady=(0, 10), side=tk.LEFT)

window.mainloop()
