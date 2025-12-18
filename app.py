import tkinter as tk
from tkinter import ttk,messagebox
from textblob import TextBlob
from datetime import datetime
history = []
sentiment_count = {
    "positive": 0,
    "negative": 0,
    "neutral": 0
}
def analyze_sentiment():
    text = input_box.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Empty Input", "Please enter some text.")
        return
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    sentiment_count[sentiment.lower()] += 1
    history.append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "text": text,
        "sentiment": sentiment
    })
    result_label.config(text=f"Detected Sentiment: {sentiment}")
    update_stats()
    update_history()
    input_box.delete("1.0", tk.END)
def update_stats():
    stats_text.set(
        f"Positive: {sentiment_count['positive']}   "
        f"Negative: {sentiment_count['negative']}   "
        f"Neutral: {sentiment_count['neutral']}"
    )
def update_history():
    history_box.delete(0, tk.END)
    for item in history:
        history_box.insert(
            tk.END,
            f"[{item['time']}] {item['text']} → {item['sentiment']}"
        )
def reset_data():
    if not history:
        return
    history.clear()
    for k in sentiment_count:
        sentiment_count[k] = 0
    update_stats()
    history_box.delete(0, tk.END)
    result_label.config(text="Detected Sentiment: ---")
def exit_app():
    report = (
        f"FINAL REPORT\n\n"
        f"Total Messages: {len(history)}\n"
        f"Positive: {sentiment_count['positive']}\n"
        f"Negative: {sentiment_count['negative']}\n"
        f"Neutral: {sentiment_count['neutral']}"
    )
    messagebox.showinfo("Sentiment Report", report)
    app.destroy()
app = tk.Tk()
app.title("Sentiment Spy")
app.geometry("720x520")
app.resizable(False, False)
style = ttk.Style(app)
style.theme_use("clam")
header = tk.Label(
    app,
    text="Sentiment Spy ",
    font=("Segoe UI", 24, "bold"),
    fg="#333"
)
header.pack(pady=10)
subtitle = tk.Label(
    app,
    text="Analyze text sentiment in real time",
    font=("Segoe UI", 11),
    fg="#666"
)
subtitle.pack()
input_frame = ttk.Frame(app)
input_frame.pack(pady=15)
input_box = tk.Text(
    input_frame,
    width=65,
    height=4,
    font=("Segoe UI", 11)
)
input_box.pack()
analyze = ttk.Button(
    app,
    text="Analyze Sentiment",
    command=analyze_sentiment
)
analyze.pack(pady=8)
result_label = tk.Label(
    app,
    text="Detected Sentiment: ---",
    font=("Segoe UI", 14, "bold"),
    fg="#0a5"
)
result_label.pack(pady=8)
stats_text = tk.StringVar()
stats_text.set("Positive: 0   Negative: 0   Neutral: 0")

stats_label = tk.Label(
    app,
    textvariable=stats_text,
    font=("Segoe UI", 11),
    fg="#444"
)
stats_label.pack(pady=5)
history_label = tk.Label(
    app,
    text="Conversation History",
    font=("Segoe UI", 12, "bold")
)
history_label.pack(pady=5)

history_box = tk.Listbox(
    app,
    width=90,
    height=8,
    font=("Segoe UI", 10)
)
history_box.pack(pady=5)
frame = ttk.Frame(app)
frame.pack(pady=15)
ttk.Button(frame, text="Reset Data", command=reset_data).grid(row=0, column=0, padx=10)
ttk.Button(frame, text="Exit & Report", command=exit_app).grid(row=0, column=1, padx=10)
footer = tk.Label(
    app,
    text="After Class Project | Sentiment Analysis using TextBlob",
    font=("Segoe UI", 9),
    fg="#777"
)
footer.pack(side=tk.BOTTOM, pady=10)
app.mainloop()
