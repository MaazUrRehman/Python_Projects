import tkinter as tk
from tkinter import ttk, messagebox
import time
import datetime
from time import strftime
import winsound
import threading

class ClockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Time Master Pro")
        self.root.geometry("850x600")
        self.root.configure(bg="#2c3e50")
        
        # Variables
        self.stopwatch_running = False
        self.stopwatch_time = 0
        self.countdown_time = 0
        self.countdown_running = False
        self.alarm_time = None
        self.alarm_set = False
        
        # Set up styles
        self.setup_styles()
        
        # Create main container
        self.main_container = tk.Frame(self.root, bg="#2c3e50")
        self.main_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Create navbar
        self.create_navbar()
        
        # Create content area
        self.content_frame = tk.Frame(self.main_container, bg="#ecf0f1", relief="raised", bd=2)
        self.content_frame.pack(fill="both", expand=True, pady=(10, 0))
        
        # Initialize pages
        self.create_digital_clock_page()
        self.create_countdown_page()
        self.create_stopwatch_page()
        self.create_alarm_page()
        
        # Show digital clock by default
        self.show_page("digital_clock")
        
        # Start clock update
        self.update_clock()
    
    def setup_styles(self):
        # Configure ttk styles
        style = ttk.Style()
        style.theme_use('clam')
        
        # Navbar button style
        style.configure('Nav.TButton', 
                       font=('Arial', 12, 'bold'),
                       foreground='white',
                       background='#3498db',
                       borderwidth=0,
                       focusthickness=0,
                       focuscolor='none',
                       padding=10)
        style.map('Nav.TButton', 
                 background=[('active', '#2980b9'), ('pressed', '#1c5a7d')])
        
        # Control button style
        style.configure('Control.TButton', 
                       font=('Arial', 10, 'bold'),
                       foreground='white',
                       background='#2ecc71',
                       borderwidth=0,
                       padding=8)
        style.map('Control.TButton', 
                 background=[('active', '#27ae60'), ('pressed', '#1e8449')])
        
        # Stop button style
        style.configure('Stop.TButton', 
                       font=('Arial', 10, 'bold'),
                       foreground='white',
                       background='#e74c3c',
                       borderwidth=0,
                       padding=8)
        style.map('Stop.TButton', 
                 background=[('active', '#c0392b'), ('pressed', '#922b21')])
        
        # Alarm button style
        style.configure('Alarm.TButton', 
                       font=('Arial', 10, 'bold'),
                       foreground='white',
                       background='#9b59b6',
                       borderwidth=0,
                       padding=8)
        style.map('Alarm.TButton', 
                 background=[('active', '#8e44ad'), ('pressed', '#6c3483')])
    
    def create_navbar(self):
        navbar_frame = tk.Frame(self.main_container, bg="#34495e", height=60)
        navbar_frame.pack(fill="x", pady=(0, 10))
        navbar_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(navbar_frame, text="TIME MASTER PRO", 
                              font=("Arial", 20, "bold"), 
                              fg="#ecf0f1", bg="#34495e")
        title_label.pack(side="left", padx=20)
        
        # Navbar buttons
        buttons_frame = tk.Frame(navbar_frame, bg="#34495e")
        buttons_frame.pack(side="right", padx=20)
        
        nav_buttons = [
            ("Digital Clock", "digital_clock"),
            ("Count Down", "countdown"),
            ("Stopwatch", "stopwatch"),
            ("Alarm", "alarm")
        ]
        
        for text, page in nav_buttons:
            btn = ttk.Button(buttons_frame, text=text, style='Nav.TButton',
                            command=lambda p=page: self.show_page(p))
            btn.pack(side="left", padx=5)
    
    def create_digital_clock_page(self):
        self.digital_clock_frame = tk.Frame(self.content_frame, bg="#ecf0f1")
        
        # Main clock display
        self.clock_label = tk.Label(self.digital_clock_frame, 
                                   font=("ds-digital", 70, "bold"),
                                   bg="#2c3e50", fg="#1abc9c")
        self.clock_label.pack(pady=50)
        
        # Date display
        self.date_label = tk.Label(self.digital_clock_frame,
                                  font=("Arial", 24),
                                  bg="#ecf0f1", fg="#34495e")
        self.date_label.pack(pady=10)
        
        # Decorative elements
        deco_frame = tk.Frame(self.digital_clock_frame, bg="#ecf0f1")
        deco_frame.pack(pady=20)
        
        for i in range(10):
            dot = tk.Label(deco_frame, text="•", font=("Arial", 20),
                          fg="#3498db" if i%2==0 else "#e74c3c", bg="#ecf0f1")
            dot.pack(side="left", padx=5)
    
    def create_countdown_page(self):
        self.countdown_frame = tk.Frame(self.content_frame, bg="#ecf0f1")
        
        # Title
        title = tk.Label(self.countdown_frame, text="COUNTDOWN TIMER",
                        font=("Arial", 24, "bold"),
                        bg="#ecf0f1", fg="#34495e")
        title.pack(pady=20)
        
        # Time display
        self.countdown_display = tk.Label(self.countdown_frame,
                                         text="00:00:00",
                                         font=("ds-digital", 60, "bold"),
                                         bg="#2c3e50", fg="#e74c3c",
                                         width=12)
        self.countdown_display.pack(pady=10)
        
        # Time input
        input_frame = tk.Frame(self.countdown_frame, bg="#ecf0f1")
        input_frame.pack(pady=20)
        
        # Hours
        tk.Label(input_frame, text="Hours:", font=("Arial", 12),
                bg="#ecf0f1", fg="#34495e").grid(row=0, column=0, padx=5, pady=5)
        self.hour_spinbox = tk.Spinbox(input_frame, from_=0, to=23, width=5,
                                       font=("Arial", 12), justify="center")
        self.hour_spinbox.grid(row=0, column=1, padx=5, pady=5)
        
        # Minutes
        tk.Label(input_frame, text="Minutes:", font=("Arial", 12),
                bg="#ecf0f1", fg="#34495e").grid(row=0, column=2, padx=5, pady=5)
        self.minute_spinbox = tk.Spinbox(input_frame, from_=0, to=59, width=5,
                                         font=("Arial", 12), justify="center")
        self.minute_spinbox.grid(row=0, column=3, padx=5, pady=5)
        
        # Seconds
        tk.Label(input_frame, text="Seconds:", font=("Arial", 12),
                bg="#ecf0f1", fg="#34495e").grid(row=0, column=4, padx=5, pady=5)
        self.second_spinbox = tk.Spinbox(input_frame, from_=0, to=59, width=5,
                                         font=("Arial", 12), justify="center")
        self.second_spinbox.grid(row=0, column=5, padx=5, pady=5)
        
        # Control buttons
        button_frame = tk.Frame(self.countdown_frame, bg="#ecf0f1")
        button_frame.pack(pady=20)
        
        self.start_countdown_btn = ttk.Button(button_frame, text="START", 
                                             style='Control.TButton',
                                             command=self.start_countdown)
        self.start_countdown_btn.pack(side="left", padx=10)
        
        self.pause_countdown_btn = ttk.Button(button_frame, text="PAUSE", 
                                             style='Stop.TButton',
                                             command=self.pause_countdown,
                                             state="disabled")
        self.pause_countdown_btn.pack(side="left", padx=10)
        
        self.reset_countdown_btn = ttk.Button(button_frame, text="RESET", 
                                             style='Stop.TButton',
                                             command=self.reset_countdown)
        self.reset_countdown_btn.pack(side="left", padx=10)
    
    def create_stopwatch_page(self):
        self.stopwatch_frame = tk.Frame(self.content_frame, bg="#ecf0f1")
        
        # Title
        title = tk.Label(self.stopwatch_frame, text="STOPWATCH",
                        font=("Arial", 24, "bold"),
                        bg="#ecf0f1", fg="#34495e")
        title.pack(pady=20)
        
        # Time display
        self.stopwatch_display = tk.Label(self.stopwatch_frame,
                                         text="00:00:00.00",
                                         font=("ds-digital", 60, "bold"),
                                         bg="#2c3e50", fg="#3498db",
                                         width=15)
        self.stopwatch_display.pack(pady=10)
        
        # Laps display
        self.lap_frame = tk.Frame(self.stopwatch_frame, bg="#ecf0f1")
        self.lap_frame.pack(pady=10, fill="both", expand=True, padx=20)
        
        # Scrollbar for laps
        scrollbar = tk.Scrollbar(self.lap_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.lap_listbox = tk.Listbox(self.lap_frame, 
                                      font=("Arial", 10),
                                      bg="#f8f9fa",
                                      yscrollcommand=scrollbar.set,
                                      height=8)
        self.lap_listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.lap_listbox.yview)
        
        # Control buttons
        button_frame = tk.Frame(self.stopwatch_frame, bg="#ecf0f1")
        button_frame.pack(pady=20)
        
        self.start_stopwatch_btn = ttk.Button(button_frame, text="START", 
                                             style='Control.TButton',
                                             command=self.start_stopwatch)
        self.start_stopwatch_btn.pack(side="left", padx=10)
        
        self.lap_stopwatch_btn = ttk.Button(button_frame, text="LAP", 
                                           style='Alarm.TButton',
                                           command=self.record_lap,
                                           state="disabled")
        self.lap_stopwatch_btn.pack(side="left", padx=10)
        
        self.stop_stopwatch_btn = ttk.Button(button_frame, text="STOP", 
                                            style='Stop.TButton',
                                            command=self.stop_stopwatch,
                                            state="disabled")
        self.stop_stopwatch_btn.pack(side="left", padx=10)
        
        self.reset_stopwatch_btn = ttk.Button(button_frame, text="RESET", 
                                             style='Stop.TButton',
                                             command=self.reset_stopwatch)
        self.reset_stopwatch_btn.pack(side="left", padx=10)
    
    def create_alarm_page(self):
        self.alarm_frame = tk.Frame(self.content_frame, bg="#ecf0f1")
        
        # Title
        title = tk.Label(self.alarm_frame, text="ALARM CLOCK",
                        font=("Arial", 24, "bold"),
                        bg="#ecf0f1", fg="#34495e")
        title.pack(pady=20)
        
        # Current time display
        self.alarm_clock_label = tk.Label(self.alarm_frame,
                                         font=("ds-digital", 40, "bold"),
                                         bg="#2c3e50", fg="#9b59b6")
        self.alarm_clock_label.pack(pady=10)
        
        # Alarm time display
        self.alarm_set_label = tk.Label(self.alarm_frame,
                                       text="Alarm not set",
                                       font=("Arial", 18),
                                       bg="#ecf0f1", fg="#e74c3c")
        self.alarm_set_label.pack(pady=10)
        
        # Time input
        input_frame = tk.Frame(self.alarm_frame, bg="#ecf0f1")
        input_frame.pack(pady=20)
        
        # Hour
        tk.Label(input_frame, text="Hour:", font=("Arial", 12),
                bg="#ecf0f1", fg="#34495e").grid(row=0, column=0, padx=5, pady=5)
        self.alarm_hour = tk.Spinbox(input_frame, from_=1, to=12, width=5,
                                     font=("Arial", 12), justify="center")
        self.alarm_hour.grid(row=0, column=1, padx=5, pady=5)
        
        # Minute
        tk.Label(input_frame, text="Minute:", font=("Arial", 12),
                bg="#ecf0f1", fg="#34495e").grid(row=0, column=2, padx=5, pady=5)
        self.alarm_minute = tk.Spinbox(input_frame, from_=0, to=59, width=5,
                                       font=("Arial", 12), justify="center")
        self.alarm_minute.grid(row=0, column=3, padx=5, pady=5)
        
        # AM/PM
        tk.Label(input_frame, text="AM/PM:", font=("Arial", 12),
                bg="#ecf0f1", fg="#34495e").grid(row=0, column=4, padx=5, pady=5)
        self.alarm_ampm = ttk.Combobox(input_frame, values=["AM", "PM"], 
                                       width=5, font=("Arial", 12),
                                       state="readonly")
        self.alarm_ampm.current(0)
        self.alarm_ampm.grid(row=0, column=5, padx=5, pady=5)
        
        # Control buttons
        button_frame = tk.Frame(self.alarm_frame, bg="#ecf0f1")
        button_frame.pack(pady=20)
        
        self.set_alarm_btn = ttk.Button(button_frame, text="SET ALARM", 
                                       style='Alarm.TButton',
                                       command=self.set_alarm)
        self.set_alarm_btn.pack(side="left", padx=10)
        
        self.cancel_alarm_btn = ttk.Button(button_frame, text="CANCEL ALARM", 
                                          style='Stop.TButton',
                                          command=self.cancel_alarm)
        self.cancel_alarm_btn.pack(side="left", padx=10)
    
    def show_page(self, page_name):
        # Hide all pages
        for frame in [self.digital_clock_frame, self.countdown_frame, 
                      self.stopwatch_frame, self.alarm_frame]:
            frame.pack_forget()
        
        # Show selected page
        if page_name == "digital_clock":
            self.digital_clock_frame.pack(fill="both", expand=True)
        elif page_name == "countdown":
            self.countdown_frame.pack(fill="both", expand=True)
        elif page_name == "stopwatch":
            self.stopwatch_frame.pack(fill="both", expand=True)
        elif page_name == "alarm":
            self.alarm_frame.pack(fill="both", expand=True)
            self.update_alarm_clock()
    
    def update_clock(self):
        # Update digital clock
        current_time = strftime('%H:%M:%S %p')
        self.clock_label.config(text=current_time)
        
        # Update date
        current_date = strftime('%A, %B %d, %Y')
        self.date_label.config(text=current_date)
        
        # Update alarm page clock
        if self.alarm_frame.winfo_ismapped():
            self.update_alarm_clock()
        
        # Check alarm
        if self.alarm_set and self.alarm_time:
            current = datetime.datetime.now().strftime("%I:%M %p")
            if current == self.alarm_time:
                self.trigger_alarm()
        
        # Schedule next update
        self.root.after(1000, self.update_clock)
    
    def update_alarm_clock(self):
        current_time = strftime('%I:%M:%S %p')
        self.alarm_clock_label.config(text=current_time)
    
    def start_countdown(self):
        try:
            hours = int(self.hour_spinbox.get())
            minutes = int(self.minute_spinbox.get())
            seconds = int(self.second_spinbox.get())
            
            self.countdown_time = hours * 3600 + minutes * 60 + seconds
            
            if self.countdown_time <= 0:
                messagebox.showwarning("Invalid Time", "Please enter a valid time greater than 0.")
                return
            
            self.countdown_running = True
            self.start_countdown_btn.config(state="disabled")
            self.pause_countdown_btn.config(state="normal")
            self.update_countdown()
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers.")
    
    def update_countdown(self):
        if self.countdown_running and self.countdown_time > 0:
            hours = self.countdown_time // 3600
            minutes = (self.countdown_time % 3600) // 60
            seconds = self.countdown_time % 60
            
            time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            self.countdown_display.config(text=time_str)
            
            self.countdown_time -= 1
            self.root.after(1000, self.update_countdown)
        elif self.countdown_time <= 0:
            self.countdown_display.config(text="00:00:00")
            self.start_countdown_btn.config(state="normal")
            self.pause_countdown_btn.config(state="disabled")
            self.countdown_running = False
            # Play sound when countdown finishes
            self.play_alarm_sound()
            messagebox.showinfo("Countdown Complete", "Countdown timer has finished!")
    
    def pause_countdown(self):
        self.countdown_running = False
        self.start_countdown_btn.config(state="normal")
        self.pause_countdown_btn.config(state="disabled")
    
    def reset_countdown(self):
        self.countdown_running = False
        self.countdown_time = 0
        self.countdown_display.config(text="00:00:00")
        self.start_countdown_btn.config(state="normal")
        self.pause_countdown_btn.config(state="disabled")
        self.hour_spinbox.delete(0, tk.END)
        self.hour_spinbox.insert(0, "0")
        self.minute_spinbox.delete(0, tk.END)
        self.minute_spinbox.insert(0, "0")
        self.second_spinbox.delete(0, tk.END)
        self.second_spinbox.insert(0, "0")
    
    def start_stopwatch(self):
        self.stopwatch_running = True
        self.start_stopwatch_btn.config(state="disabled")
        self.stop_stopwatch_btn.config(state="normal")
        self.lap_stopwatch_btn.config(state="normal")
        self.update_stopwatch()
    
    def update_stopwatch(self):
        if self.stopwatch_running:
            self.stopwatch_time += 1
            hours = self.stopwatch_time // 360000
            minutes = (self.stopwatch_time % 360000) // 6000
            seconds = (self.stopwatch_time % 6000) // 100
            milliseconds = self.stopwatch_time % 100
            
            time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:02d}"
            self.stopwatch_display.config(text=time_str)
            
            self.root.after(10, self.update_stopwatch)
    
    def stop_stopwatch(self):
        self.stopwatch_running = False
        self.start_stopwatch_btn.config(state="normal")
        self.stop_stopwatch_btn.config(state="disabled")
        self.lap_stopwatch_btn.config(state="disabled")
    
    def record_lap(self):
        if self.stopwatch_running:
            hours = self.stopwatch_time // 360000
            minutes = (self.stopwatch_time % 360000) // 6000
            seconds = (self.stopwatch_time % 6000) // 100
            milliseconds = self.stopwatch_time % 100
            
            lap_time = f"{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:02d}"
            lap_num = self.lap_listbox.size() + 1
            self.lap_listbox.insert(tk.END, f"Lap {lap_num}: {lap_time}")
            self.lap_listbox.yview(tk.END)
    
    def reset_stopwatch(self):
        self.stopwatch_running = False
        self.stopwatch_time = 0
        self.stopwatch_display.config(text="00:00:00.00")
        self.start_stopwatch_btn.config(state="normal")
        self.stop_stopwatch_btn.config(state="disabled")
        self.lap_stopwatch_btn.config(state="disabled")
        self.lap_listbox.delete(0, tk.END)
    
    def set_alarm(self):
        try:
            hour = int(self.alarm_hour.get())
            minute = int(self.alarm_minute.get())
            ampm = self.alarm_ampm.get()
            
            if hour < 1 or hour > 12:
                messagebox.showwarning("Invalid Hour", "Hour must be between 1 and 12.")
                return
            if minute < 0 or minute > 59:
                messagebox.showwarning("Invalid Minute", "Minute must be between 0 and 59.")
                return
            
            # Format alarm time string
            self.alarm_time = f"{hour:02d}:{minute:02d} {ampm}"
            self.alarm_set = True
            self.alarm_set_label.config(text=f"Alarm set for: {self.alarm_time}", fg="#2ecc71")
            messagebox.showinfo("Alarm Set", f"Alarm set for {self.alarm_time}")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers.")
    
    def cancel_alarm(self):
        self.alarm_set = False
        self.alarm_time = None
        self.alarm_set_label.config(text="Alarm not set", fg="#e74c3c")
    
    def trigger_alarm(self):
        # Show alarm message
        messagebox.showinfo("Alarm", f"Alarm time reached: {self.alarm_time}")
        
        # Play alarm sound in a separate thread
        threading.Thread(target=self.play_alarm_sound, daemon=True).start()
        
        # Reset alarm
        self.cancel_alarm()
    
    def play_alarm_sound(self):
        # Play beep sound for 5 seconds
        try:
            for _ in range(5):  # 5 seconds
                winsound.Beep(1000, 1000)  # Frequency 1000Hz, duration 1000ms
        except:
            # Fallback if winsound is not available
            print("\a")  # System beep
            time.sleep(5)

def main():
    root = tk.Tk()
    app = ClockApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()