import tkinter as tk
from tkinter import ttk, messagebox
import CalculateX as calc
import threading

class CalculateXUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ClaculateX - All-in-One Calculator")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # Set dark theme
        self.root.config(bg="#1e1e1e")
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure dark theme colors
        dark_bg = "#1e1e1e"
        darker_bg = "#2d2d2d"
        white_text = "#ffffff"
        
        style.configure('TFrame', background=dark_bg, foreground=white_text)
        style.configure('TLabel', background=dark_bg, foreground=white_text)
        style.configure('TButton', background=darker_bg, foreground=white_text)
        style.configure('TEntry', fieldbackground=darker_bg, foreground=white_text, background=darker_bg)
        style.configure('TCombobox', fieldbackground=darker_bg, foreground=white_text, background=darker_bg)
        style.configure('TNotebook', background=dark_bg, foreground=white_text)
        style.configure('TNotebook.Tab', padding=[20, 10])
        style.map('TButton', background=[('active', '#404040')])
        
        # Create notebook (tabbed interface)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_calculator_tab()
        self.create_length_tab()
        self.create_weight_tab()
        self.create_temperature_tab()
        self.create_currency_tab()
        self.create_pressure_tab()
        self.create_weather_tab()
        
    def create_calculator_tab(self):
        """Create the basic calculator tab"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Calculator")
        
        # Title
        title_label = ttk.Label(tab, text="Basic Calculator", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Input frame
        input_frame = ttk.Frame(tab)
        input_frame.pack(padx=20, pady=10)
        
        ttk.Label(input_frame, text="First Number:", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.calc_num1 = ttk.Entry(input_frame, width=20)
        self.calc_num1.grid(row=0, column=1, pady=5, padx=10)
        
        ttk.Label(input_frame, text="Operator:", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.calc_operator = ttk.Combobox(input_frame, values=["+", "-", "*", "/"], width=17, state="readonly")
        self.calc_operator.grid(row=1, column=1, pady=5, padx=10)
        
        ttk.Label(input_frame, text="Second Number:", font=("Arial", 10)).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.calc_num2 = ttk.Entry(input_frame, width=20)
        self.calc_num2.grid(row=2, column=1, pady=5, padx=10)
        
        # Button
        ttk.Button(input_frame, text="Calculate", command=self.perform_calculation).grid(row=3, column=0, columnspan=2, pady=15)
        
        # Result
        ttk.Label(input_frame, text="Result:", font=("Arial", 10)).grid(row=4, column=0, sticky=tk.W, pady=5)
        self.calc_result = ttk.Label(input_frame, text="", font=("Arial", 11, "bold"), foreground="#00ff00")
        self.calc_result.grid(row=4, column=1, pady=5, padx=10, sticky=tk.W)
    
    def perform_calculation(self):
        """Perform basic calculation"""
        try:
            num1 = float(self.calc_num1.get())
            num2 = float(self.calc_num2.get())
            operator = self.calc_operator.get()
            
            if not operator:
                messagebox.showerror("Error", "Please select an operator")
                return
            
            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    messagebox.showerror("Error", "Division by zero is not allowed!")
                    return
                result = num1 / num2
            
            self.calc_result.config(text=f"{result:.4f}")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
    
    def create_length_tab(self):
        """Create length conversion tab"""
        self.create_conversion_tab("Length", calc.LENGTH_TO_CENTIMETERS.keys())
    
    def create_weight_tab(self):
        """Create weight conversion tab"""
        self.create_conversion_tab("Weight", calc.WEIGHT_TO_KG.keys())
    
    def create_pressure_tab(self):
        """Create pressure conversion tab"""
        self.create_conversion_tab("Pressure", calc.PRESSURE_TO_PA.keys())
    
    def create_temperature_tab(self):
        """Create temperature conversion tab"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Temperature")
        
        title_label = ttk.Label(tab, text="Temperature Converter", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        input_frame = ttk.Frame(tab)
        input_frame.pack(padx=20, pady=10)
        
        ttk.Label(input_frame, text="Value:", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        temp_value = ttk.Entry(input_frame, width=20)
        temp_value.grid(row=0, column=1, pady=5, padx=10)
        
        ttk.Label(input_frame, text="From Unit:", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        from_unit = ttk.Combobox(input_frame, values=["C", "F", "K"], width=17, state="readonly")
        from_unit.grid(row=1, column=1, pady=5, padx=10)
        
        ttk.Label(input_frame, text="To Unit:", font=("Arial", 10)).grid(row=2, column=0, sticky=tk.W, pady=5)
        to_unit = ttk.Combobox(input_frame, values=["C", "F", "K"], width=17, state="readonly")
        to_unit.grid(row=2, column=1, pady=5, padx=10)
        
        result_label = ttk.Label(input_frame, text="Result:", font=("Arial", 10))
        result_label.grid(row=3, column=0, sticky=tk.W, pady=5)
        result_display = ttk.Label(input_frame, text="", font=("Arial", 11, "bold"), foreground="#00ff00")
        result_display.grid(row=3, column=1, pady=5, padx=10, sticky=tk.W)
        
        def convert_temperature():
            try:
                value = float(temp_value.get())
                from_u = from_unit.get().lower()
                to_u = to_unit.get().lower()
                
                if not from_u or not to_u:
                    messagebox.showerror("Error", "Please select units")
                    return
                
                result = calc.convert_temperature(value, from_u, to_u)
                result_display.config(text=f"{result:.4f} {to_u.upper()}")
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")
        
        ttk.Button(input_frame, text="Convert", command=convert_temperature).grid(row=4, column=0, columnspan=2, pady=15)
    
    def create_currency_tab(self):
        """Create currency conversion tab"""
        self.create_conversion_tab("Currency", calc.CURRENCY_TO_USD.keys())
    
    def create_conversion_tab(self, name, units):
        """Generic conversion tab creator"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=name)
        
        title_label = ttk.Label(tab, text=f"{name} Converter", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        input_frame = ttk.Frame(tab)
        input_frame.pack(padx=20, pady=10)
        
        ttk.Label(input_frame, text="Value:", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        value_entry = ttk.Entry(input_frame, width=20)
        value_entry.grid(row=0, column=1, pady=5, padx=10)
        
        ttk.Label(input_frame, text="From Unit:", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        from_unit = ttk.Combobox(input_frame, values=sorted(list(units)), width=17, state="readonly")
        from_unit.grid(row=1, column=1, pady=5, padx=10)
        
        ttk.Label(input_frame, text="To Unit:", font=("Arial", 10)).grid(row=2, column=0, sticky=tk.W, pady=5)
        to_unit = ttk.Combobox(input_frame, values=sorted(list(units)), width=17, state="readonly")
        to_unit.grid(row=2, column=1, pady=5, padx=10)
        
        result_label = ttk.Label(input_frame, text="Result:", font=("Arial", 10))
        result_label.grid(row=3, column=0, sticky=tk.W, pady=5)
        result_display = ttk.Label(input_frame, text="", font=("Arial", 11, "bold"), foreground="#00ff00")
        result_display.grid(row=3, column=1, pady=5, padx=10, sticky=tk.W)
        
        def convert():
            try:
                value = float(value_entry.get())
                from_u = from_unit.get().lower()
                to_u = to_unit.get().lower()
                
                if not from_u or not to_u:
                    messagebox.showerror("Error", "Please select units")
                    return
                
                if name == "Length":
                    result = calc.convert_length(value, from_u, to_u)
                elif name == "Weight":
                    result = calc.convert_weight(value, from_u, to_u)
                elif name == "Pressure":
                    result = calc.convert_pressure(value, from_u, to_u)
                elif name == "Currency":
                    result = calc.convert_currency(value, from_u, to_u)
                
                result_display.config(text=f"{result:.4f} {to_u}")
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")
            except KeyError:
                messagebox.showerror("Error", "Invalid unit selected")
        
        ttk.Button(input_frame, text="Convert", command=convert).grid(row=4, column=0, columnspan=2, pady=15)
    
    def create_weather_tab(self):
        """Create weather tab"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Weather & Distance")
        
        title_label = ttk.Label(tab, text="Weather & Distance Calculator", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Input frame
        input_frame = ttk.Frame(tab)
        input_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        ttk.Label(input_frame, text="City Name:", font=("Arial", 10)).pack(pady=5)
        city_entry = ttk.Entry(input_frame, width=30)
        city_entry.pack(pady=5)
        
        # Status label
        status_label = ttk.Label(input_frame, text="", font=("Arial", 9), foreground="#87ceeb")
        status_label.pack(pady=10)
        
        # Result frame
        result_frame = ttk.Frame(input_frame)
        result_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        result_text = tk.Text(result_frame, height=12, width=70, font=("Arial", 9), wrap=tk.WORD, bg="#2d2d2d", fg="#ffffff")
        result_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=result_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        result_text.config(yscrollcommand=scrollbar.set)
        
        def get_weather():
            city = city_entry.get().strip()
            if not city:
                messagebox.showerror("Error", "Please enter a city name")
                return
            
            status_label.config(text="Fetching weather data...", foreground="#87ceeb")
            result_text.config(state=tk.NORMAL)
            result_text.delete("1.0", tk.END)
            self.root.update()
            
            def fetch():
                try:
                    weather_data = calc.get_current_weather(city)
                    result_text.config(state=tk.NORMAL)
                    result_text.insert(tk.END, weather_data["message"])
                    status_label.config(text="Weather data fetched successfully!", foreground="#00ff00")
                except Exception as e:
                    result_text.config(state=tk.NORMAL)
                    result_text.insert(tk.END, f"Error: {str(e)}")
                    status_label.config(text="Error fetching data", foreground="#ff6b6b")
            
            thread = threading.Thread(target=fetch, daemon=True)
            thread.start()
        
        ttk.Button(input_frame, text="Get Weather", command=get_weather).pack(pady=10)

def main():
    root = tk.Tk()
    app = CalculateXUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
