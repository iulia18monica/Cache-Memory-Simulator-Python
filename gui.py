import customtkinter as ctk
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

class CacheLineRow(ctk.CTkFrame):
    def __init__(self, master, index, **kwargs):
        super().__init__(master, corner_radius=10, fg_color="#2b2b2b", **kwargs)
        self.pack(pady=4, padx=5, fill="x")

        self.grid_columnconfigure(3, weight=1)

        # Index
        self.lbl_index = ctk.CTkLabel(self, text=f"IDX {index}", width=50, height=30,
                                      fg_color="#404040", corner_radius=6, font=("Roboto Medium", 11))
        self.lbl_index.grid(row=0, column=0, padx=10, pady=8)

        # Valid
        self.indicator = ctk.CTkLabel(self, text="INV", width=40, text_color="gray", font=("Roboto", 10, "bold"))
        self.indicator.grid(row=0, column=1, padx=5)

        # Tag
        self.lbl_tag = ctk.CTkLabel(self, text="Tag: -", font=("Roboto Mono", 12), text_color="#aaaaaa", width=60)
        self.lbl_tag.grid(row=0, column=2, padx=5)

        # Data (Block)
        self.lbl_data = ctk.CTkLabel(self, text="[ - - - - ]", font=("Consolas", 12), text_color="white", anchor="w")
        self.lbl_data.grid(row=0, column=3, padx=10, sticky="w")

    def update_content(self, valid, tag, data):
        if valid:
            self.indicator.configure(text="VAL", text_color="#2ecc71")
            self.lbl_tag.configure(text=f"Tag: {tag}")
            data_str = str(data)
            self.lbl_data.configure(text=data_str)
        else:
            self.indicator.configure(text="INV", text_color="gray")
            self.lbl_tag.configure(text="Tag: -")
            self.lbl_data.configure(text="[ - - - - ]")

    def flash(self, color_hex):
        original = "#2b2b2b"
        self.configure(fg_color=color_hex)
        self.after(200, lambda: self.configure(fg_color="#3a3a3a"))
        self.after(400, lambda: self.configure(fg_color=original))

class ModernCacheApp(ctk.CTk):
    def __init__(self, memory, cache):
        super().__init__()
        self.memory = memory
        self.cache = cache

        self.cache_size = getattr(self.cache, 'cache_size', getattr(self.cache, 'num_lines', 8))

        self.title("Simulator Cache Direct-Mapped")
        self.geometry("950x700")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_cache_view()

    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        ctk.CTkLabel(self.sidebar, text="CACHE CONTROL", font=("Roboto", 20, "bold")).pack(pady=(30, 20))

        # INPUT ADRESĂ
        self.entry_addr = ctk.CTkEntry(self.sidebar, placeholder_text="Adresa (int)...")
        self.entry_addr.pack(pady=10)
        self.entry_addr.bind("<Return>", lambda e: self.on_access())

        # BUTON ACCES (Albastru)
        self.btn_access = ctk.CTkButton(self.sidebar, text="Accesează", command=self.on_access,
                                        fg_color="#1f6aa5", hover_color="#144870")
        self.btn_access.pack(pady=5)

        # BUTON RESET (Roșu)
        self.btn_clear = ctk.CTkButton(self.sidebar, text="Reset Cache", command=self.on_clear,
                                       fg_color="#c0392b", hover_color="#922b21")
        self.btn_clear.pack(pady=5)

        ctk.CTkFrame(self.sidebar, height=2, fg_color="gray30").pack(fill="x", padx=20, pady=20)

        # STATISTICI
        self.stat_hits = self.create_stat_badge("HITS", "0", "#2ecc71")
        self.stat_miss = self.create_stat_badge("MISSES", "0", "#e74c3c")
        self.stat_evict = self.create_stat_badge("EVICTIONS", "0", "#f39c12")

        # LOG BOX
        self.log_box = ctk.CTkTextbox(self.sidebar, width=220, height=200, fg_color="#1a1a1a", text_color="#00ff00")
        self.log_box.pack(pady=30, padx=10)

    def create_stat_badge(self, label, value, color):
        f = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        f.pack(pady=2)
        ctk.CTkLabel(f, text=f"{label}: ").pack(side="left")
        v = ctk.CTkLabel(f, text=value, text_color=color, font=("Roboto", 12, "bold"))
        v.pack(side="left")
        return v

    def create_cache_view(self):
        self.right_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.right_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        self.scroll_frame = ctk.CTkScrollableFrame(self.right_frame, corner_radius=15, fg_color="#1a1a1a")
        self.scroll_frame.pack(fill="both", expand=True)

        self.cache_rows = []
        for i in range(self.cache_size):
            self.cache_rows.append(CacheLineRow(self.scroll_frame, index=i))

    def log(self, msg):
        self.log_box.insert("end", f"> {msg}\n")
        self.log_box.see("end")

    # FUNCȚIA DE RESET
    def on_clear(self):
        #Reset logic backend
        self.cache.clear()

        #Reset statistici vizuale
        self.stat_hits.configure(text="0")
        self.stat_miss.configure(text="0")
        self.stat_evict.configure(text="0")

        #Reset rânduri vizuale
        for row in self.cache_rows:
            # Valid=False, Tag=0, Data=[]
            row.update_content(False, 0, [])

        #Mesaj în log
        self.log_box.delete("0.0", "end")  # Opțional: șterge tot logul vechi
        self.log("--- SYSTEM RESET ---")

    def on_access(self):
        try:
            val_str = self.entry_addr.get()
            if not val_str: return
            addr = int(val_str)
        except ValueError:
            self.log("Eroare: Introdu un număr.")
            return

        tag, index, offset = self.cache.decode_address(addr)
        data_block = self.memory.read_block(addr)

        is_hit, val_returned, evicted = self.cache.access(addr, data_block)

        status = "HIT" if is_hit else "MISS"
        if evicted:
            status += " (EVICT)"

        if index < len(self.cache_rows):
            line = self.cache.lines[index]
            self.cache_rows[index].update_content(line.valid, line.tag, line.data)

            color = "#14522d" if is_hit else "#631c1c"
            self.cache_rows[index].flash(color)

            self.log(f"Addr:{addr} (T:{tag} I:{index}) -> {status}")
            self.log(f"Valoare citită: {val_returned}")

        self.stat_hits.configure(text=str(self.cache.hits))
        self.stat_miss.configure(text=str(self.cache.misses))
        self.stat_evict.configure(text=str(self.cache.evictions))