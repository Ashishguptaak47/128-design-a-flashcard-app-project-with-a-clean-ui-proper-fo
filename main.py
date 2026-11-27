import os
import json
import tkinter as tk
import customtkinter as ctk
from typing import List, Dict

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

DATA_FILE = "data/flashcards.json"

class FlashcardManager:
    def __init__(self, filepath: str = DATA_FILE):
        self.filepath = filepath
        self.cards: List[Dict[str, str]] = []
        self.load_cards()

    py_default_cards = [
        {"question": "What is the time complexity of binary search?", "answer": "O(log n)"},
        {"question": "What does SOLID stand for in OOP?", "answer": "Single responsibility, Open-closed, Liskov substitution, Interface segregation, Dependency inversion"},
        {"question": "What is a Python decorator?", "answer": "A function that takes another function as an argument, extending its behavior without explicitly modifying it."}
    ]

    def load_cards(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, "r") as f:
                    self.cards = json.load(f)
            except Exception:
                self.cards = self.py_default_cards.copy()
        else:
            self.cards = self.py_default_cards.copy()
            self.save_cards()

    def save_cards(self):
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        with open(self.filepath, "w") as f:
            json.dump(self.cards, f, indent=4)

    def add_card(self, question: str, answer: str):
        if question.strip() and answer.strip():
            self.cards.append({"question": question.strip(), "answer": answer.strip()})
            self.save_cards()
            return True
        return False

    def delete_card(self, index: int):
        if 0 <= index < len(self.cards):
            self.cards.pop(index)
            self.save_cards()

class FlashcardApp(ctk.CTk):
    def __init__(self, manager: FlashcardManager):
        super().__init__()
        self.manager = manager
        self.title("Flashcard Master")
        self.geometry("700x500")
        
        self.current_index = 0
        self.showing_answer = False

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.create_header()
        self.create_content_frame()
        self.show_card_view()

    def create_header(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=20, pady=10)
        
        title = ctk.CTkLabel(header, text="Flashcard App", font=ctk.CTkFont(size=22, weight="bold"))
        title.pack(side="left")

        btn_add = ctk.CTkButton(header, text="+ Add Card", command=self.show_add_view, width=100)
        btn_add.pack(side="right", padx=5)
        
        btn_study = ctk.CTkButton(header, text="Study", command=self.show_card_view, width=80)
        btn_study.pack(side="right", padx=5)

    def create_content_frame(self):
        self.content_frame = ctk.CTkFrame(self)
        self.content_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.content_frame.grid_rowconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_card_view(self):
        self.clear_content() 
        self.showing_answer = False

        if not self.manager.cards:
            lbl = ctk.CTkLabel(self.content_frame, text="No flashcards available. Add some!", font=ctk.CTkFont(size=16))
            lbl.grid(row=0, column=0)
            return

        container = ctk.CTkFrame(self.content_frame, fg_color=("#f0f0f0", "#2b2b2b"))
        container.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.lbl_counter = ctk.CTkLabel(container, text=f"Card {self.current_index + 1} of {len(self.manager.cards)}")
        self.lbl_counter.grid(row=0, column=0, sticky="nw", padx=20, pady=10)

        self.card_btn = ctk.CTkButton(
            container, 
            text=self.get_current_text(),
            font=ctk.CTkFont(size=18, weight="bold"),
            command=self.flip_card,
            fg_color=("#ffffff", "#1f1f1f"),
            text_color=("#000000", "#ffffff"),
            hover_color=("#e0e0e0", "#2f2f2f"
        )
        self.card_btn.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)

        nav_frame = ctk.CTkFrame(container, fg_color="transparent")
        nav_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=15)
        nav_frame.grid_columnconfigure((0, 1), weight=1)

        btn_prev = ctk.CTkButton(nav_frame, text="<< Prev", command=self.prev_card)
        btn_prev.grid(row=0, column=0, padx=5, sticky="e")

        btn_next = ctk.CTkButton(nav_frame, text="Next >>", command=self.next_card)
        btn_next.grid(row=0, column=1, padx=5, sticky="w")

    def get_current_text(self):
        if not self.manager.cards:
            return ""
        card = self.manager.cards[self.current_index]
        if self.showing_answer:
            return f"ANSWER:\n\n{card['answer']}"
        else:
            return f"QUESTION:\n\n{card['question']}"

    def flip_card(self):
        if not self.manager.cards:
            return
        self.showing_answer = not self.showing_answer
        self.card_btn.configure(text=self.get_current_text())

    def next_card(self):
        if not self.manager.cards:
            return
        self.current_index = (self.current_index + 1) % len(self.manager.cards)
        self.showing_answer = False
        self.show_card_view()

    def prev_card(self):
        if not self.manager.cards:
            return
        self.current_index = (self.current_index - 1) % len(self.manager.cards)
        self.showing_answer = False
        self.show_card_view()

    def show_add_view(self):
        self.clear_content()
        
        form = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        form.grid(row=0, column=0, sticky="nsew", padx=40, pady=40)
        form.grid_columnconfigure(0, weight=1)

        lbl_title = ctk.CTkLabel(form, text="Create New Flashcard", font=ctk.CTkFont(size=18, weight="bold"))
        lbl_title.grid(row=0, column=0, sticky="w", pady=(0, 10))

        lbl_q = ctk.CTkLabel(form, text="Question:")
        lbl_q.grid(row=1, column=0, sticky="w")
        self.txt_q = ctk.CTkTextbox(form, height=80)
        self.txt_q.grid(row=2, column=0, sticky="ew", pady=(0, 10))

        lbl_a = ctk.CTkLabel(form, text="Answer:")
        lbl_a.grid(row=3, column=0, sticky="w")
        self.txt_a = ctk.CTkTextbox(form, height=80)
        self.txt_a.grid(row=4, column=0, sticky="ew", pady=(0, 15))

        btn_submit = ctk.CTkButton(form, text="Save Card", command=self.save_new_card)
        btn_submit.grid(row=5, column=0, sticky="e")

    def save_new_card(self):
        q = self.txt_q.get("1.0", "end-1c")
        a = self.txt_a.get("1.0", "end-1c")
        if self.manager.add_card(q, a):
            self.current_index = len(self.manager.cards) - 1
            self.show_card_view()

if __name__ == "__main__":
    manager = FlashcardManager()
    app = FlashcardApp(manager)
    app.mainloop()
