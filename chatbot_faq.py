import tkinter as tk
from tkinter import ttk, messagebox
import re
from difflib import SequenceMatcher

# FAQ Database
faqs = {
    "What is Python?": "Python is a high-level, interpreted programming language known for its simplicity and readability. It's widely used in web development, data science, and artificial intelligence.",
    "How do I install Python?": "Visit python.org, download the latest version, and run the installer. Make sure to check 'Add Python to PATH' during installation.",
    "What is machine learning?": "Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed.",
    "What are the types of machine learning?": "There are three main types: Supervised Learning (labeled data), Unsupervised Learning (unlabeled data), and Reinforcement Learning (reward-based).",
    "What is deep learning?": "Deep learning is a subset of machine learning that uses neural networks with multiple layers to process data and make predictions.",
    "What is a neural network?": "A neural network is a computational model inspired by biological neurons. It consists of interconnected layers that process information.",
    "How do I start with AI?": "Begin by learning Python, then study mathematics (linear algebra, calculus), learn machine learning libraries like scikit-learn, and practice with datasets.",
    "What is NLP?": "Natural Language Processing (NLP) is a field of AI that focuses on enabling computers to understand, interpret, and generate human language.",
    "What are popular AI frameworks?": "Popular AI frameworks include TensorFlow, PyTorch, Keras, scikit-learn, and OpenAI's GPT models.",
    "How do I improve my coding skills?": "Practice regularly, work on real projects, contribute to open-source, read others' code, and participate in coding challenges.",
}

def preprocess_text(text):
    """Convert text to lowercase and remove special characters"""
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text

def calculate_similarity(text1, text2):
    """Calculate similarity between two texts using SequenceMatcher"""
    text1 = preprocess_text(text1)
    text2 = preprocess_text(text2)
    return SequenceMatcher(None, text1, text2).ratio()

def find_best_match(user_question):
    """Find the best matching FAQ for user question"""
    best_match = None
    highest_score = 0
    
    for faq_question in faqs.keys():
        score = calculate_similarity(user_question, faq_question)
        if score > highest_score:
            highest_score = score
            best_match = faq_question
    
    # Return match if similarity is above 0.3 (30%)
    if highest_score >= 0.3:
        return best_match, faqs[best_match], highest_score
    else:
        return None, "I couldn't find a matching answer. Please rephrase your question or ask something else.", highest_score

def send_message():
    """Process user message and display chatbot response"""
    user_input = input_field.get().strip()
    
    if not user_input:
        messagebox.showwarning("Warning", "Please enter a question!")
        return
    
    # Add user message to chat
    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, f"\n👤 You: {user_input}\n", "user")
    
    # Find best match
    matched_question, response, score = find_best_match(user_input)
    
    # Add bot response
    confidence = int(score * 100)
    if matched_question:
        response_text = f"\n🤖 Bot: {response}\n[Confidence: {confidence}%]\n"
        chat_display.insert(tk.END, response_text, "bot")
    else:
        response_text = f"\n🤖 Bot: {response}\n"
        chat_display.insert(tk.END, response_text, "bot_error")
    
    chat_display.config(state=tk.DISABLED)
    chat_display.see(tk.END)  # Auto-scroll to bottom
    
    input_field.delete(0, tk.END)  # Clear input field
    input_field.focus()

def show_all_faqs():
    """Display all available FAQs"""
    faq_text = "📚 Available FAQs:\n" + "="*50 + "\n"
    for i, (question, answer) in enumerate(faqs.items(), 1):
        faq_text += f"\n{i}. Q: {question}\n   A: {answer}\n"
    
    faq_window = tk.Toplevel(root)
    faq_window.title("All FAQs")
    faq_window.geometry("700x600")
    
    text_widget = tk.Text(faq_window, wrap=tk.WORD, font=("Arial", 10), bg="#f5f5f5")
    text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    text_widget.insert(tk.END, faq_text)
    text_widget.config(state=tk.DISABLED)

def clear_chat():
    """Clear chat history"""
    chat_display.config(state=tk.NORMAL)
    chat_display.delete(1.0, tk.END)
    chat_display.config(state=tk.DISABLED)

# GUI Setup
root = tk.Tk()
root.title("🤖 AI Chatbot - FAQ Assistant")
root.geometry("800x700")
root.configure(bg="#f0f0f0")

# Title
title_label = tk.Label(root, text="🤖 AI Chatbot - FAQ Assistant", font=("Arial", 18, "bold"), 
                       bg="#2c3e50", fg="white", pady=15)
title_label.pack(fill=tk.X)

# Info label
info_label = tk.Label(root, text="Ask any question and I'll find the best matching answer from our knowledge base!", 
                      font=("Arial", 10), bg="#ecf0f1", fg="#2c3e50", pady=10)
info_label.pack(fill=tk.X, padx=10, pady=5)

# Main frame
main_frame = tk.Frame(root, bg="#f0f0f0")
main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Chat display
chat_label = tk.Label(main_frame, text="💬 Chat History:", font=("Arial", 11, "bold"), bg="#f0f0f0")
chat_label.pack(anchor=tk.W, pady=(0, 5))

chat_display = tk.Text(main_frame, height=20, width=95, font=("Arial", 10), 
                       bg="white", relief=tk.SUNKEN, bd=2, state=tk.DISABLED)
chat_display.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

# Configure text tags for styling
chat_display.tag_config("user", foreground="#2980b9", font=("Arial", 10, "bold"))
chat_display.tag_config("bot", foreground="#27ae60", font=("Arial", 10, "bold"))
chat_display.tag_config("bot_error", foreground="#e74c3c", font=("Arial", 10, "bold"))

# Input frame
input_frame = tk.Frame(main_frame, bg="#f0f0f0")
input_frame.pack(fill=tk.X, pady=(10, 0))

input_label = tk.Label(input_frame, text="✉️  Your Question:", font=("Arial", 11, "bold"), bg="#f0f0f0")
input_label.pack(anchor=tk.W, pady=(0, 5))

input_field = tk.Entry(input_frame, font=("Arial", 11), bg="white", relief=tk.SUNKEN, bd=2)
input_field.pack(fill=tk.X, pady=(0, 10))
input_field.bind("<Return>", lambda e: send_message())  # Send on Enter key

# Button frame
button_frame = tk.Frame(main_frame, bg="#f0f0f0")
button_frame.pack(fill=tk.X, pady=10)

send_btn = tk.Button(button_frame, text="📤 Send Message", command=send_message, 
                     bg="#3498db", fg="white", font=("Arial", 11, "bold"), padx=15, pady=8, relief=tk.RAISED, bd=2)
send_btn.pack(side=tk.LEFT, padx=5)

faq_btn = tk.Button(button_frame, text="📚 View All FAQs", command=show_all_faqs, 
                    bg="#9b59b6", fg="white", font=("Arial", 11, "bold"), padx=15, pady=8, relief=tk.RAISED, bd=2)
faq_btn.pack(side=tk.LEFT, padx=5)

clear_btn = tk.Button(button_frame, text="🗑️ Clear Chat", command=clear_chat, 
                      bg="#e74c3c", fg="white", font=("Arial", 11, "bold"), padx=15, pady=8, relief=tk.RAISED, bd=2)
clear_btn.pack(side=tk.LEFT, padx=5)

# Welcome message
chat_display.config(state=tk.NORMAL)
welcome_text = "🤖 Welcome to AI Chatbot - FAQ Assistant!\n\nI can answer questions about Python, Machine Learning, AI, and more.\n\nTry asking me something! (e.g., 'What is Python?' or 'How do I start with AI?')\n\n"
chat_display.insert(tk.END, welcome_text, "bot")
chat_display.config(state=tk.DISABLED)

root.mainloop()
