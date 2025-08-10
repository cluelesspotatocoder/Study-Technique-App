import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from PIL import Image, ImageTk
import math
import json
from datetime import date, timedelta, datetime
import os
import random

# --- Color Scheme ---
COLORS = {
    'primary': '#2C3E50',      # Dark blue-gray
    'secondary': '#3498DB',    # Blue
    'accent': '#E74C3C',       # Red
    'success': '#27AE60',      # Green
    'warning': '#F39C12',      # Orange
    'background': '#ECF0F1',   # Light gray
    'card': '#FFFFFF',         # White
    'text': '#2C3E50',         # Dark text
    'light_text': '#7F8C8D',   # Light gray text
    'gradient_start': '#667eea',
    'gradient_end': '#764ba2'
}

# --- Enhanced Button Style ---
def create_styled_button(parent, text, command=None, bg_color=None, width=25, font_size=14):
    bg_color = bg_color or COLORS['secondary']
    btn = tk.Button(
        parent, 
        text=text,
        command=command,
        font=("Segoe UI", font_size, "bold"),
        bg=bg_color,
        fg='white',
        activebackground='#2980B9',
        activeforeground='white',
        relief='flat',
        padx=20,
        pady=12,
        cursor='hand2',
        width=width,
        borderwidth=0
    )
    
    # Hover effects
    def on_enter(e):
        btn.config(bg='#2980B9')
    
    def on_leave(e):
        btn.config(bg=bg_color)
    
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    
    return btn

# --- Main Window Setup ---
root = tk.Tk()
root.title("Study Techniques Pro")
root.geometry("800x600")
root.configure(bg=COLORS['background'])

# Configure styles for ttk widgets
style = ttk.Style()
style.theme_use('clam')

# Configure grid weights for proper resizing
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

# --- Frame Container ---
frames = {}

def show_frame(name):
    frames[name].tkraise()

# --- MENU FRAME ---
menu_frame = tk.Frame(root, bg=COLORS['background'])
menu_frame.grid(row=0, column=0, sticky="nsew")
frames["menu"] = menu_frame

# Header with gradient effect
header_frame = tk.Frame(menu_frame, bg=COLORS['primary'], height=120)
header_frame.pack(fill='x')
header_frame.pack_propagate(False)

title_label = tk.Label(
    header_frame, 
    text="✨ Study Techniques Pro", 
    font=("Segoe UI", 28, "bold"),
    bg=COLORS['primary'],
    fg='white'
)
title_label.pack(expand=True)

subtitle_label = tk.Label(
    header_frame,
    text="Boost your productivity with advanced study methods",
    font=("Segoe UI", 12),
    bg=COLORS['primary'],
    fg='#BDC3C7'
)
subtitle_label.pack(pady=(0, 20))

# Main menu buttons container
buttons_frame = tk.Frame(menu_frame, bg=COLORS['background'])
buttons_frame.pack(expand=True, fill='both', pady=50)

btn_pomodoro = create_styled_button(
    buttons_frame, 
    "🍅 Pomodoro Timer", 
    command=lambda: show_frame("pomodoro"),
    bg_color=COLORS['accent']
)
btn_pomodoro.pack(pady=15)

btn_flashcards = create_styled_button(
    buttons_frame, 
    "🧠 Smart Flashcards", 
    command=lambda: show_frame("flashcards"),
    bg_color=COLORS['secondary']
)
btn_flashcards.pack(pady=15)

btn_spaced = create_styled_button(
    buttons_frame, 
    "📅 Spaced Repetition", 
    command=lambda: show_frame("spaced"),
    bg_color=COLORS['success']
)
btn_spaced.pack(pady=15)

btn_notes = create_styled_button(
    buttons_frame, 
    "📓 Study Notes", 
    command=lambda: show_frame("notes"),
    bg_color=COLORS['warning']
)
btn_notes.pack(pady=15)

# --- POMODORO FRAME ---
pomodoro_frame = tk.Frame(root, bg='#FFF5F5')
pomodoro_frame.grid(row=0, column=0, sticky="nsew")
frames["pomodoro"] = pomodoro_frame

# Pomodoro timer variables
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 15
reps = 0
timer = None

# Pomodoro timer functions
def reset_timer():
    global reps, timer
    if timer:
        root.after_cancel(timer)
    reps = 0
    canvas.itemconfig(timer_text, text="25:00")
    title_label_pomo.config(text="Ready to Focus", fg=COLORS['primary'])
    check_marks.config(text="")
    progress_var.set(0)

def start_timer():
    global reps
    reps += 1
    if reps % 8 == 0:
        count_down(LONG_BREAK_MIN * 60)
        title_label_pomo.config(text="🌟 Long Break Time!", fg=COLORS['accent'])
        progress_var.set(100)
    elif reps % 2 == 0:
        count_down(SHORT_BREAK_MIN * 60)
        title_label_pomo.config(text="☕ Short Break", fg=COLORS['secondary'])
        progress_var.set(50)
    else:
        count_down(WORK_MIN * 60)
        title_label_pomo.config(text="🔥 Focus Time!", fg=COLORS['success'])
        progress_var.set(25)

def count_down(count):
    global timer
    minutes = math.floor(count / 60)
    seconds = count % 60
    if seconds < 10:
        seconds = f"0{seconds}"
    canvas.itemconfig(timer_text, text=f"{minutes}:{seconds}")
    if count > 0:
        timer = root.after(1000, count_down, count - 1)
    else:
        start_timer()
        marks = "✅" * (reps // 2)
        check_marks.config(text=marks)

# Pomodoro Header
pomo_header = tk.Frame(pomodoro_frame, bg=COLORS['accent'], height=80)
pomo_header.pack(fill='x')
pomo_header.pack_propagate(False)

title_label_pomo = tk.Label(
    pomo_header, 
    text="🍅 Pomodoro Timer", 
    font=("Segoe UI", 24, "bold"), 
    fg="white", 
    bg=COLORS['accent']
)
title_label_pomo.pack(expand=True)

# Main timer area
timer_frame = tk.Frame(pomodoro_frame, bg='#FFF5F5')
timer_frame.pack(expand=True, fill='both', pady=40)

# Timer circle with shadow effect
canvas = tk.Canvas(timer_frame, width=300, height=300, highlightthickness=0, bg='#FFF5F5')
canvas.pack()

# Create shadow circle
canvas.create_oval(50, 50, 250, 250, fill='#E8E8E8', outline='')
# Create main timer circle
canvas.create_oval(45, 45, 245, 245, fill='white', outline=COLORS['accent'], width=4)
timer_text = canvas.create_text(145, 145, text="25:00", fill=COLORS['primary'], font=("Segoe UI", 32, "bold"))

# Progress bar
progress_var = tk.DoubleVar()
progress_frame = tk.Frame(timer_frame, bg='#FFF5F5')
progress_frame.pack(pady=20)

tk.Label(progress_frame, text="Session Progress:", font=("Segoe UI", 12), bg='#FFF5F5').pack()
progress_bar = ttk.Progressbar(
    progress_frame, 
    variable=progress_var, 
    maximum=100, 
    length=300,
    style="TProgressbar"
)
progress_bar.pack(pady=5)

# Control buttons
button_frame = tk.Frame(pomodoro_frame, bg='#FFF5F5')
button_frame.pack(pady=10)  # Reduced from 20 to 10

start_button = create_styled_button(button_frame, "▶️ Start", start_timer, COLORS['success'], width=12, font_size=12)
start_button.pack(side=tk.LEFT, padx=10)

reset_button = create_styled_button(button_frame, "🔄 Reset", reset_timer, COLORS['warning'], width=12, font_size=12)
reset_button.pack(side=tk.RIGHT, padx=10)

# Check marks
check_marks = tk.Label(pomodoro_frame, font=("Segoe UI", 16), bg='#FFF5F5', fg=COLORS['success'])
check_marks.pack(pady=5)  # Reduced from 10 to 5

# Back button slightly higher
back_button_pomo = create_styled_button(
    pomodoro_frame, "← Back to Menu", lambda: show_frame("menu"),
    COLORS['primary'], width=15, font_size=11
)
back_button_pomo.pack(pady=10)  # Reduced from 20 to 10


# --- FLASHCARDS FRAME ---
flashcards_frame = tk.Frame(root, bg='#F8F9FA')
flashcards_frame.grid(row=0, column=0, sticky="nsew")
frames["flashcards"] = flashcards_frame

# Flashcards Header
flash_header = tk.Frame(flashcards_frame, bg=COLORS['secondary'], height=80)
flash_header.pack(fill='x')
flash_header.pack_propagate(False)

tk.Label(flash_header, text="🧠 Smart Flashcards", font=("Segoe UI", 24, "bold"), bg=COLORS['secondary'], fg='white').pack(expand=True)

flashcards = [
    {"question": "You've received a trouble ticket that monitor is not working; what is the first thing you should do?", "answer": "The thing you should do is check to see if all cables are plugged in correctly. First check power, then video signal cable and if both check out make sure that computer itself is powered on."},
    {"question": "What does CPU stand for?", "answer": "Central Processing Unit"},
    {"question": "What is Safe Mode, how do you get to it, and what is it used for?", "answer": "In order to reach Safe Mode, computer must be restarted and by pressing F8 key before the OS loads. Safe Mode is used to troubleshoot driver issues, hardware issues and remove viruses or unwanted software."},
    {"question": "What is an IP Address and how to find it?", "answer": "IP address is a number assigned to your computer to identify its existence/location on a network. You can find your IP address by opening Command Prompt and typing 'ipconfig/all'."},
]

card_index = [0]
showing_answer = [False]

# Card container with shadow
card_container = tk.Frame(flashcards_frame, bg='#F8F9FA')
card_container.pack(expand=True, fill='both', padx=40, pady=40)

# Shadow frame
shadow_frame = tk.Frame(card_container, bg='#DDD', height=4)
shadow_frame.pack(fill='x')

# Main card
card_frame = tk.Frame(card_container, bg='white', relief='flat', bd=0)
card_frame.pack(fill='both', expand=True)

# Card header
card_header = tk.Frame(card_frame, bg=COLORS['secondary'], height=50)
card_header.pack(fill='x')
card_header.pack_propagate(False)

card_number = tk.Label(card_header, text=f"Card {card_index[0] + 1} of {len(flashcards)}", 
                      font=("Segoe UI", 12, "bold"), bg=COLORS['secondary'], fg='white')
card_number.pack(expand=True)

# Card content
card_text = tk.StringVar()
card_text.set(flashcards[card_index[0]]["question"])

card_content = tk.Frame(card_frame, bg='white')
card_content.pack(fill='both', expand=True, padx=30, pady=30)

card_label = tk.Label(
    card_content, 
    textvariable=card_text, 
    font=("Segoe UI", 14), 
    wraplength=600,
    bg='white',
    fg=COLORS['text'],
    justify='center'
)
card_label.pack(expand=True)

def flip_card():
    if showing_answer[0]:
        card_text.set(flashcards[card_index[0]]["question"])
        flip_btn.config(text="💡 Show Answer")
    else:
        card_text.set(flashcards[card_index[0]]["answer"])
        flip_btn.config(text="❓ Show Question")
    showing_answer[0] = not showing_answer[0]

def next_card():
    card_index[0] = (card_index[0] + 1) % len(flashcards)
    card_text.set(flashcards[card_index[0]]["question"])
    card_number.config(text=f"Card {card_index[0] + 1} of {len(flashcards)}")
    showing_answer[0] = False
    flip_btn.config(text="💡 Show Answer")

# Control buttons
controls_frame = tk.Frame(card_frame, bg='white')
controls_frame.pack(pady=20)

flip_btn = create_styled_button(controls_frame, "💡 Show Answer", flip_card, COLORS['secondary'], width=15, font_size=12)
flip_btn.pack(side=tk.LEFT, padx=10)

next_btn = create_styled_button(controls_frame, "➡️ Next Card", next_card, COLORS['success'], width=15, font_size=12)
next_btn.pack(side=tk.RIGHT, padx=10)

back_button_flash = create_styled_button(flashcards_frame, "← Back to Menu", lambda: show_frame("menu"), COLORS['primary'], width=15, font_size=11)
back_button_flash.pack(pady=20)

# --- SPACED REPETITION FRAME ---
DATA_FILE = "spaced_cards.json"

def today_iso():
    return date.today().isoformat()

def parse_iso(d):
    return datetime.fromisoformat(d).date() if isinstance(d, str) else d

class SpacedRepetitionFrame(tk.Frame):
    def __init__(self, master, data_file=DATA_FILE, **kwargs):
        super().__init__(master, bg='#F0FFF0', **kwargs)
        self.data_file = data_file
        self.cards = []
        self.current_card_idx = None
        self.showing_answer = False

        self._build_ui()
        self._load_data()
        self._refresh_due_list()

    def _default_card(self, q, a):
        return {
            "question": q,
            "answer": a,
            "repetition": 0,
            "interval": 0,
            "ef": 2.5,
            "due": today_iso(),
            "last_reviewed": None
        }

    def _load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r", encoding="utf-8") as f:
                    self.cards = json.load(f)
            except Exception:
                messagebox.showwarning("Load error", "Failed to load spaced repetition data — starting fresh.")
                self.cards = []
        else:
            self.cards = []
            self._save_data()

    def _save_data(self):
        try:
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump(self.cards, f, indent=2, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Save error", f"Could not save data: {e}")

    def _apply_sm2(self, card, quality):
        if quality < 3:
            card["repetition"] = 0
            card["interval"] = 1
        else:
            card["repetition"] += 1
            if card["repetition"] == 1:
                card["interval"] = 1
            elif card["repetition"] == 2:
                card["interval"] = 6
            else:
                card["interval"] = round(card["interval"] * card["ef"])
        
        ef = card.get("ef", 2.5)
        ef = ef + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
        if ef < 1.3:
            ef = 1.3
        card["ef"] = ef
        
        next_due = date.today() + timedelta(days=card["interval"])
        card["due"] = next_due.isoformat()
        card["last_reviewed"] = date.today().isoformat()

    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg=COLORS['success'], height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="📅 Spaced Repetition", font=("Segoe UI", 24, "bold"), 
                bg=COLORS['success'], fg='white').pack(expand=True)

        # Main content area
        main_frame = tk.Frame(self, bg='#F0FFF0')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        # Card display area
        self.card_frame = tk.Frame(main_frame, bg='white', relief='flat', bd=1)
        self.card_frame.pack(fill='both', expand=True, pady=(0, 20))

        self.card_text = tk.StringVar()
        self.card_label = tk.Label(
            self.card_frame, 
            textvariable=self.card_text, 
            font=("Segoe UI", 16), 
            wraplength=600, 
            justify="center",
            bg='white',
            fg=COLORS['text'],
            padx=40,
            pady=40
        )
        self.card_label.pack(expand=True, fill="both")

        # Button controls
        controls_frame = tk.Frame(main_frame, bg='#F0FFF0')
        controls_frame.pack(fill='x', pady=10)

        self.show_btn = create_styled_button(controls_frame, "👁️ Show Answer", self._show_answer, COLORS['secondary'], width=12, font_size=12)
        self.show_btn.pack(side=tk.LEFT, padx=5)

        self.correct_btn = create_styled_button(controls_frame, "✅ Correct", lambda: self._mark_result(5), COLORS['success'], width=12, font_size=12)
        self.correct_btn.pack(side=tk.LEFT, padx=5)
        self.correct_btn.config(state="disabled")

        self.again_btn = create_styled_button(controls_frame, "❌ Again", lambda: self._mark_result(2), COLORS['accent'], width=12, font_size=12)
        self.again_btn.pack(side=tk.LEFT, padx=5)
        self.again_btn.config(state="disabled")

        # Add new card section
        add_frame = tk.Frame(main_frame, bg='white', relief='flat', bd=1)
        add_frame.pack(fill='x', pady=20)

        tk.Label(add_frame, text="➕ Add New Card", font=("Segoe UI", 14, "bold"), bg='white', fg=COLORS['text']).pack(pady=10)

        entry_frame = tk.Frame(add_frame, bg='white')
        entry_frame.pack(fill='x', padx=20, pady=10)

        tk.Label(entry_frame, text="Question:", font=("Segoe UI", 11), bg='white').pack(anchor='w')
        self.q_entry = tk.Entry(entry_frame, width=60, font=("Segoe UI", 11))
        self.q_entry.pack(fill='x', pady=(0,10))

        tk.Label(entry_frame, text="Answer:", font=("Segoe UI", 11), bg='white').pack(anchor='w')
        self.a_entry = tk.Entry(entry_frame, width=60, font=("Segoe UI", 11))
        self.a_entry.pack(fill='x', pady=(0,15))

        create_styled_button(add_frame, "➕ Add Card", self._add_card_from_entries, COLORS['secondary'], width=12, font_size=11).pack(pady=10)

        # Status
        self.status_var = tk.StringVar()
        self.status_label = tk.Label(main_frame, textvariable=self.status_var, font=("Segoe UI", 11), 
                                   fg=COLORS['light_text'], bg='#F0FFF0')
        self.status_label.pack(pady=10)

    def _refresh_due_list(self):
        today = date.today()
        due_cards = [i for i,c in enumerate(self.cards) if parse_iso(c.get("due", today_iso())) <= today]
        if due_cards:
            self.current_card_idx = due_cards[0]
            self._display_card(self.current_card_idx, show_answer=False)
            self.status_var.set(f"📚 {len(due_cards)} card(s) ready for review!")
        else:
            self.current_card_idx = None
            future_dates = [parse_iso(c.get("due")) for c in self.cards if c.get("due")]
            if future_dates:
                next_due = min(future_dates)
                days = (next_due - today).days
                self.card_text.set(f"🎉 All caught up!\nNext review in {days} day(s).")
                self.status_var.set(f"Next due: {next_due.isoformat()}")
            else:
                self.card_text.set("📝 No cards in deck yet.\nAdd some below to get started!")
                self.status_var.set("Deck is empty")

            self.show_btn.config(state="disabled")
            self.correct_btn.config(state="disabled")
            self.again_btn.config(state="disabled")

    def _display_card(self, idx, show_answer=False):
        c = self.cards[idx]
        self.card_text.set(c["question"] if not show_answer else c["answer"])
        self.showing_answer = show_answer
        self.show_btn.config(state="normal")
        self.correct_btn.config(state="disabled" if not show_answer else "normal")
        self.again_btn.config(state="disabled" if not show_answer else "normal")
        due = c.get("due", today_iso())
        self.status_var.set(f"Due: {due}  |  EF: {c.get('ef',2.5):.2f}  |  Reviews: {c.get('repetition',0)}")

    def _show_answer(self):
        if self.current_card_idx is None:
            return
        self._display_card(self.current_card_idx, show_answer=True)

    def _mark_result(self, quality):
        if self.current_card_idx is None:
            return
        card = self.cards[self.current_card_idx]
        self._apply_sm2(card, quality)
        self._save_data()
        self._refresh_due_list()

    def _add_card_from_entries(self):
        q = self.q_entry.get().strip()
        a = self.a_entry.get().strip()
        if not q or not a:
            messagebox.showwarning("Missing Information", "Please enter both question and answer.")
            return
        new_card = self._default_card(q, a)
        self.cards.append(new_card)
        self._save_data()
        self.q_entry.delete(0, "end")
        self.a_entry.delete(0, "end")
        messagebox.showinfo("Success", "Card added successfully!")
        self._refresh_due_list()

# Create spaced repetition frame
spaced_frame = SpacedRepetitionFrame(root)
spaced_frame.grid(row=0, column=0, sticky="nsew")
frames["spaced"] = spaced_frame

back_button_spaced = create_styled_button(spaced_frame, "← Back to Menu", lambda: show_frame("menu"), COLORS['primary'], width=15, font_size=11)
back_button_spaced.pack(pady=20)

# --- NOTES FRAME ---
NOTES_FILE = "study_notes.json"

class NotesFrame(tk.Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg='#FFFEF7', **kwargs)
        self.notes = []
        self.current_note_index = None
        self._build_ui()
        self._load_notes()
        self._refresh_notes_list()

    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg=COLORS['warning'], height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="📓 Study Notes", font=("Segoe UI", 24, "bold"), 
                bg=COLORS['warning'], fg='white').pack(expand=True)
        
        # Main container
        main_container = tk.Frame(self, bg='#FFFEF7')
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Left panel
        left_panel = tk.Frame(main_container, bg='white', width=250, relief='flat', bd=1)
        left_panel.pack(side="left", fill="y", padx=(0, 10))
        left_panel.pack_propagate(False)
        
        tk.Label(left_panel, text="📋 Notes Collection", font=("Segoe UI", 14, "bold"), 
                bg='white', fg=COLORS['text']).pack(pady=15)
        
        # Notes listbox with custom styling
        list_frame = tk.Frame(left_panel, bg='white')
        list_frame.pack(fill="both", expand=True, padx=15, pady=(0,15))
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.notes_listbox = tk.Listbox(
            list_frame, 
            yscrollcommand=scrollbar.set, 
            font=("Segoe UI", 10),
            selectbackground=COLORS['secondary'],
            selectforeground='white',
            relief='flat',
            bd=0,
            highlightthickness=1,
            highlightcolor=COLORS['secondary']
        )
        self.notes_listbox.pack(side="left", fill="both", expand=True)
        self.notes_listbox.bind("<<ListboxSelect>>", self._on_note_select)
        
        scrollbar.config(command=self.notes_listbox.yview)
        
        # Control buttons
        btn_frame = tk.Frame(left_panel, bg='white')
        btn_frame.pack(fill="x", padx=15, pady=(0,15))
        
        create_styled_button(btn_frame, "➕ New", self._new_note, COLORS['success'], width=8, font_size=10).pack(pady=2, fill='x')
        create_styled_button(btn_frame, "🗑️ Delete", self._delete_note, COLORS['accent'], width=8, font_size=10).pack(pady=2, fill='x')
        create_styled_button(btn_frame, "🔍 Search", self._search_notes, COLORS['secondary'], width=8, font_size=10).pack(pady=2, fill='x')
        
        # Right panel - editor
        right_panel = tk.Frame(main_container, bg='white', relief='flat', bd=1)
        right_panel.pack(side="right", fill="both", expand=True)
        
        # Editor header
        editor_header = tk.Frame(right_panel, bg=COLORS['warning'], height=50)
        editor_header.pack(fill='x')
        editor_header.pack_propagate(False)
        
        tk.Label(editor_header, text="✏️ Note Editor", font=("Segoe UI", 14, "bold"), 
                bg=COLORS['warning'], fg='white').pack(expand=True)
        
        editor_content = tk.Frame(right_panel, bg='white')
        editor_content.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title section
        tk.Label(editor_content, text="Title:", font=("Segoe UI", 12, "bold"), 
                bg='white', fg=COLORS['text']).pack(anchor="w")
        self.title_entry = tk.Entry(editor_content, font=("Segoe UI", 12), relief='flat', bd=1)
        self.title_entry.pack(fill="x", pady=(5, 15))
        
        # Content section
        tk.Label(editor_content, text="Content:", font=("Segoe UI", 12, "bold"), 
                bg='white', fg=COLORS['text']).pack(anchor="w")
        
        text_frame = tk.Frame(editor_content, bg='white')
        text_frame.pack(fill="both", expand=True, pady=(5, 15))
        
        text_scrollbar = tk.Scrollbar(text_frame)
        text_scrollbar.pack(side="right", fill="y")
        
        self.content_text = tk.Text(
            text_frame, 
            yscrollcommand=text_scrollbar.set, 
            font=("Segoe UI", 11), 
            wrap="word",
            relief='flat',
            bd=1,
            padx=10,
            pady=10
        )
        self.content_text.pack(side="left", fill="both", expand=True)
        
        text_scrollbar.config(command=self.content_text.yview)
        
        # Bottom controls
        bottom_frame = tk.Frame(editor_content, bg='white')
        bottom_frame.pack(fill="x")
        
        create_styled_button(
            bottom_frame, 
            "💾 Save Note", 
            self._save_current_note, 
            COLORS['success'], 
            width=12, 
            font_size=12
        ).pack(side="left")
        
        self.info_label = tk.Label(
            bottom_frame, 
            text="", 
            font=("Segoe UI", 9), 
            fg=COLORS['light_text'],
            bg='white'
        )
        self.info_label.pack(side="right")
        
        self._clear_editor()

    def _load_notes(self):
        if os.path.exists(NOTES_FILE):
            try:
                with open(NOTES_FILE, "r", encoding="utf-8") as f:
                    self.notes = json.load(f)
            except Exception:
                self.notes = []
        else:
            self.notes = []

    def _save_notes(self):
        try:
            with open(NOTES_FILE, "w", encoding="utf-8") as f:
                json.dump(self.notes, f, indent=2, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save notes: {e}")

    def _refresh_notes_list(self):
        self.notes_listbox.delete(0, tk.END)
        for i, note in enumerate(self.notes):
            title = note.get("title", "Untitled")
            if len(title) > 25:
                title = title[:22] + "..."
            # Add emoji based on note age
            created = note.get("created", "")
            if created:
                created_date = datetime.fromisoformat(created).date()
                days_old = (date.today() - created_date).days
                if days_old == 0:
                    emoji = "🆕"
                elif days_old <= 7:
                    emoji = "📄"
                else:
                    emoji = "📋"
            else:
                emoji = "📄"
            
            self.notes_listbox.insert(tk.END, f"{emoji} {title}")

    def _on_note_select(self, event):
        selection = self.notes_listbox.curselection()
        if selection:
            self._load_note(selection[0])

    def _load_note(self, index):
        if 0 <= index < len(self.notes):
            self.current_note_index = index
            note = self.notes[index]
            
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, note.get("title", ""))
            
            self.content_text.delete("1.0", tk.END)
            self.content_text.insert("1.0", note.get("content", ""))
            
            created = note.get("created", "")
            modified = note.get("modified", "")
            if created:
                created_str = created.split('T')[0]
                if modified and modified != created:
                    modified_str = modified.split('T')[0]
                    self.info_label.config(text=f"Created: {created_str} • Modified: {modified_str}")
                else:
                    self.info_label.config(text=f"Created: {created_str}")

    def _clear_editor(self):
        self.title_entry.delete(0, tk.END)
        self.content_text.delete("1.0", tk.END)
        self.info_label.config(text="Select a note to edit or create a new one")
        self.current_note_index = None

    def _new_note(self):
        title = simpledialog.askstring("New Note", "Enter note title:", parent=self)
        if title:
            new_note = {
                "title": title,
                "content": "",
                "created": datetime.now().isoformat(),
                "modified": datetime.now().isoformat()
            }
            self.notes.append(new_note)
            self._save_notes()
            self._refresh_notes_list()
            self.notes_listbox.selection_set(len(self.notes) - 1)
            self._load_note(len(self.notes) - 1)

    def _delete_note(self):
        if self.current_note_index is not None:
            note_title = self.notes[self.current_note_index].get("title", "Untitled")
            if messagebox.askyesno("Delete Note", f"Delete '{note_title}'?\n\nThis action cannot be undone.", parent=self):
                del self.notes[self.current_note_index]
                self._save_notes()
                self._refresh_notes_list()
                self._clear_editor()
                messagebox.showinfo("Deleted", "Note deleted successfully!", parent=self)

    def _save_current_note(self):
        if self.current_note_index is not None:
            title = self.title_entry.get().strip()
            content = self.content_text.get("1.0", tk.END).strip()
            
            if not title:
                messagebox.showwarning("Warning", "Please enter a title for the note.", parent=self)
                return
            
            self.notes[self.current_note_index]["title"] = title
            self.notes[self.current_note_index]["content"] = content
            self.notes[self.current_note_index]["modified"] = datetime.now().isoformat()
            
            self._save_notes()
            self._refresh_notes_list()
            self.notes_listbox.selection_set(self.current_note_index)
            messagebox.showinfo("Success", "Note saved successfully! 💾", parent=self)
        else:
            messagebox.showinfo("Info", "Please select a note or create a new one first.", parent=self)

    def _search_notes(self):
        search_term = simpledialog.askstring("Search Notes", "Enter search term:", parent=self)
        if search_term:
            search_term = search_term.lower()
            found = []
            
            for i, note in enumerate(self.notes):
                title = note.get("title", "").lower()
                content = note.get("content", "").lower()
                if search_term in title or search_term in content:
                    found.append(i)
            
            if found:
                self.notes_listbox.selection_clear(0, tk.END)
                for i in found:
                    self.notes_listbox.selection_set(i)
                self._load_note(found[0])
                # Scroll to first result
                self.notes_listbox.see(found[0])
                messagebox.showinfo("Search Results", f"Found {len(found)} note(s) containing '{search_term}'", parent=self)
            else:
                messagebox.showinfo("Search Results", f"No notes found containing '{search_term}'", parent=self)

# Create notes frame
notes_frame = NotesFrame(root)
notes_frame.grid(row=0, column=0, sticky="nsew")
frames["notes"] = notes_frame

# Add back button to notes
back_button_notes = create_styled_button(notes_frame, "← Back to Menu", lambda: show_frame("menu"), COLORS['primary'], width=15, font_size=11)
back_button_notes.pack(pady=20)

# --- FINAL SETUP ---
# Set initial timer display
reset_timer()

# Start the application
show_frame("menu")
root.mainloop()