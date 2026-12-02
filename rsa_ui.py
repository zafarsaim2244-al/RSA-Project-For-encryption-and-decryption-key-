import tkinter as tk
from tkinter import messagebox
import subprocess
import os
import threading

ROOT = os.path.dirname(os.path.abspath(__file__))
BIN  = os.path.join(ROOT, "rsa_cli.exe" if os.name == "nt" else "rsa_cli")

WHITE       = "#FFFFFF"
BG          = "#F4F6FB"
CARD_BORDER = "#E1E6F0"
TEXT        = "#0F172A"
TEXT2       = "#475569"
TEXT3       = "#94A3B8"
BLUE        = "#3B6FE8"
BLUE_D      = "#2952C4"
BLUE_L      = "#EEF3FF"
PURPLE      = "#7C3AED"
PURPLE_L    = "#F5F3FF"
GREEN       = "#059669"
GREEN_L     = "#ECFDF5"
AMBER       = "#D97706"
AMBER_L     = "#FFFBEB"
ROSE        = "#E11D48"

SF   = ("Segoe UI", 11)
SFS  = ("Segoe UI", 9)
SFM  = ("Segoe UI", 10, "bold")
SFH  = ("Segoe UI", 13, "bold")
MONO = ("Consolas", 11)
MONOB= ("Consolas", 11, "bold")


def card(parent, **kw):
    d = dict(bg=WHITE, highlightthickness=1,
             highlightbackground=CARD_BORDER, relief="flat")
    d.update(kw)
    return tk.Frame(parent, **d)


def styled_entry(parent, default="", width=14):
    e = tk.Entry(parent, font=MONO, bg=WHITE, fg=TEXT, width=width,
                 insertbackground=BLUE, relief="flat",
                 highlightthickness=2, highlightbackground=CARD_BORDER,
                 highlightcolor=BLUE)
    e.insert(0, default)
    e.bind("<FocusIn>",  lambda ev: e.config(highlightbackground=BLUE,  bg=BLUE_L))
    e.bind("<FocusOut>", lambda ev: e.config(highlightbackground=CARD_BORDER, bg=WHITE))
    return e


def build_binary():
    subprocess.run(["g++", "-std=c++17", "-O2",
                    "rsa.cpp", "rsa_cli.cpp", "-o", BIN],
                   cwd=ROOT, check=True)


def animate_btn(step=0):
    seq = [BLUE_D, BLUE, PURPLE, BLUE, BLUE_D]
    if step < len(seq):
        run_btn.config(bg=seq[step])
        root.after(70, animate_btn, step + 1)
    else:
        run_btn.config(bg=BLUE)


def run_rsa():
    p   = entry_p.get().strip()
    q   = entry_q.get().strip()
    e_in= entry_e.get().strip()
    msg = entry_msg.get("1.0", "end-1c").strip()
    
    if not p or not q or not e_in:
        messagebox.showerror("Missing input", "Please enter p, q, and e.")
        return
    if not msg:
        messagebox.showerror("Missing input", "Please enter a message.")
        return

    animate_btn()
    set_status("Running…", BLUE)
    run_btn.config(state="disabled", text="Running…")
    root.update()

    def worker():
        try:
            build_binary()
            # Pass p, q, e, and msg to the CLI
            proc = subprocess.run([BIN, p, q, e_in, msg], cwd=ROOT,
                                  capture_output=True, text=True, check=True)
            vals = dict(line.split("=", 1)
                        for line in proc.stdout.strip().splitlines())
            vals["p"] = p
            vals["q"] = q
            vals["plain"] = msg
            root.after(0, lambda: display_results(vals))
            root.after(0, lambda: set_status("Done.", GREEN))
        except subprocess.CalledProcessError as ex:
            err = ex.stderr.strip() if ex.stderr else str(ex)
            root.after(0, lambda: set_status(err, ROSE))
            root.after(0, lambda: messagebox.showerror("Error", err))
        except Exception as ex:
            root.after(0, lambda: set_status(str(ex), ROSE))
            root.after(0, lambda: messagebox.showerror("Error", str(ex)))
        finally:
            root.after(0, lambda: run_btn.config(
                state="normal", text="Run RSA  ▶"))

    threading.Thread(target=worker, daemon=True).start()


def set_status(msg, color):
    status_dot.config(fg=color)
    status_lbl.config(text=msg, fg=color)


# ---------- GLOBAL MOUSEWHEEL HANDLER ----------
def _global_scroll(event):
    x, y = root.winfo_pointerxy()
    w = root.winfo_containing(x, y)
    inside = False
    while w is not None:
        if w is result_body or w is result_canvas:
            inside = True
            break
        w = w.master
    if not inside:
        return

    if event.num == 4:
        result_canvas.yview_scroll(-2, "units")
    elif event.num == 5:
        result_canvas.yview_scroll(2, "units")
    else:
        delta = event.delta
        if abs(delta) >= 120:
            steps = int(-delta / 120)
        else:
            steps = -2 if delta > 0 else 2
        result_canvas.yview_scroll(steps, "units")


def show_placeholder():
    for w in result_body.winfo_children():
        w.destroy()
    ph = tk.Frame(result_body, bg=WHITE)
    ph.pack(fill="both", expand=True, pady=80)
    tk.Label(ph, text="🔐", font=("Segoe UI", 40),
             bg=WHITE, fg=CARD_BORDER).pack()
    tk.Label(ph, text="Results will appear here",
             font=SFH, bg=WHITE, fg=TEXT3).pack(pady=(10, 4))
    tk.Label(ph, text="Fill the inputs on the left and click Run RSA",
             font=SFS, bg=WHITE, fg=TEXT3).pack()


# ---------- Result rendering ----------
RBORDER = {BLUE: "#BFDBFE", PURPLE: "#DDD6FE", GREEN: "#A7F3D0"}


def result_card(parent, label, value, accent, light):
    f = tk.Frame(parent, bg=light, highlightthickness=1,
                 highlightbackground=RBORDER.get(accent, CARD_BORDER))
    f.pack(fill="x", pady=(0, 10))
    tk.Frame(f, bg=accent, height=3).pack(fill="x")
    top = tk.Frame(f, bg=light)
    top.pack(fill="x", padx=16, pady=(10, 0))
    tk.Label(top, text=label, font=SFM, bg=light, fg=accent).pack(side="left")
    bot = tk.Frame(f, bg=light)
    bot.pack(fill="x", padx=16, pady=(4, 12))
    tk.Label(bot, text=value, font=MONOB, bg=light, fg=TEXT,
             wraplength=360, justify="left").pack(anchor="w")


def kv_card(parent, label, value, accent, light, rborder):
    f = tk.Frame(parent, bg=light, highlightthickness=1,
                 highlightbackground=rborder)
    f.pack(side="left", fill="both", expand=True, padx=(0, 8))
    tk.Frame(f, bg=accent, height=3).pack(fill="x")
    inner = tk.Frame(f, bg=light)
    inner.pack(fill="x", padx=12, pady=10)
    tk.Label(inner, text=label, font=SFS, bg=light, fg=accent).pack(anchor="w")
    tk.Label(inner, text=value, font=MONOB, bg=light, fg=TEXT,
             wraplength=160, justify="left").pack(anchor="w", pady=(2, 0))


def display_results(v):
    for w in result_body.winfo_children():
        w.destroy()

    tk.Label(result_body, text="Inputs", font=SFM,
             bg=WHITE, fg=TEXT2).pack(anchor="w", pady=(0, 6))
    row0 = tk.Frame(result_body, bg=WHITE)
    row0.pack(fill="x", pady=(0, 14))
    kv_card(row0, "Prime p", v["p"], BLUE,   BLUE_L,   "#BFDBFE")
    kv_card(row0, "Prime q", v["q"], PURPLE, PURPLE_L, "#DDD6FE")

    tk.Label(result_body, text="Keys", font=SFM,
             bg=WHITE, fg=TEXT2).pack(anchor="w", pady=(0, 6))
    row1 = tk.Frame(result_body, bg=WHITE)
    row1.pack(fill="x", pady=(0, 8))
    kv_card(row1, "n (modulus)",         v["n"], BLUE,   BLUE_L,   "#BFDBFE")
    kv_card(row1, "e (public exponent)", v["e"], PURPLE, PURPLE_L, "#DDD6FE")

    row2 = tk.Frame(result_body, bg=WHITE)
    row2.pack(fill="x", pady=(0, 14))
    kv_card(row2, "d (private exponent)", v["d"], GREEN, GREEN_L, "#A7F3D0")
    kv_card(row2, "Block size",           v["k"], AMBER, AMBER_L, "#FDE68A")

    tk.Label(result_body, text="Message", font=SFM,
             bg=WHITE, fg=TEXT2).pack(anchor="w", pady=(0, 6))
    result_card(result_body, "Original message", v["plain"],      TEXT2,  "#F1F5F9")
    result_card(result_body, "Cleaned message",  v["cleaned"],    BLUE,   BLUE_L)
    result_card(result_body, "Ciphertext",       v["ciphertext"], PURPLE, PURPLE_L)
    result_card(result_body, "Decrypted",        v["recovered"],  GREEN,  GREEN_L)

    tk.Label(result_body, text="Detailed Math Steps", font=SFM,
             bg=WHITE, fg=TEXT2).pack(anchor="w", pady=(10, 6))

    p_val = int(v["p"])
    q_val = int(v["q"])
    n_val = int(v["n"])
    e_val = int(v["e"])
    d_val = int(v["d"])
    phi = (p_val - 1) * (q_val - 1)

    steps_text = (
        f"Step 1: Select Two Prime Numbers\n"
        f"  p = {p_val}, q = {q_val}\n\n"
        f"Step 2: Calculate Modulus (n)\n"
        f"  n = p × q\n"
        f"  n = {p_val} × {q_val}\n"
        f"  n = {n_val}\n\n"
        f"Step 3: Calculate Euler's Totient Function (phi)\n"
        f"  phi = (p - 1)(q - 1)\n"
        f"  phi = ({p_val} - 1)({q_val} - 1)\n"
        f"  phi = {(p_val-1)} × {(q_val-1)}\n"
        f"  phi = {phi}\n\n"
        f"Step 4: Validate Public Exponent (e)\n"
        f"  1 < e < phi(n)\n"
        f"  GCD(e, phi(n)) = 1\n"
        f"  Selected e = {e_val}\n"
        f"  GCD({e_val}, {phi}) = 1 (valid)\n\n"
        f"Step 5: Calculate Private Exponent (d)\n"
        f"  d = e⁻¹ mod phi\n"
        f"  d × e ≡ 1 (mod phi)\n"
        f"  d = {d_val}\n"
    )

    step_frame = tk.Frame(result_body, bg="#F8FAFC", highlightthickness=1,
                          highlightbackground=CARD_BORDER)
    step_frame.pack(fill="x", pady=(0, 10))
    tk.Label(step_frame, text=steps_text, font=("Consolas", 10),
             bg="#F8FAFC", fg=TEXT2, justify="left", anchor="w").pack(
                 padx=14, pady=12, fill="x")

    result_canvas.yview_moveto(0)
    result_body.update_idletasks()
    result_canvas.configure(scrollregion=result_canvas.bbox("all"))


def on_frame_configure(event):
    result_canvas.configure(scrollregion=result_canvas.bbox("all"))


def on_canvas_configure(event):
    result_canvas.itemconfig(canvas_win, width=event.width - 2)


root = tk.Tk()
root.title("RSA Tool")
root.geometry("1080x720")
root.minsize(900, 600)
root.configure(bg=BG)

header = tk.Frame(root, bg=BLUE)
header.pack(fill="x")
tk.Label(header, text="RSA Encryption",
         font=("Segoe UI", 16, "bold"), bg=BLUE, fg=WHITE).pack(
    side="left", padx=24, pady=14)

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=24, pady=(18, 12))
main.columnconfigure(0, weight=1, uniform="half")
main.columnconfigure(1, weight=1, uniform="half")
main.rowconfigure(0, weight=1)

# ================= LEFT =================
left = card(main)
left.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
tk.Frame(left, bg=BLUE, height=4).pack(fill="x")

l_body = tk.Frame(left, bg=WHITE)
l_body.pack(fill="both", expand=True, padx=20, pady=18)

tk.Label(l_body, text="Input", font=SFH, bg=WHITE, fg=TEXT).pack(anchor="w")
tk.Label(l_body, text="Enter two primes, public exponent, and a message.",
         font=SFS, bg=WHITE, fg=TEXT3).pack(anchor="w", pady=(2, 14))

tk.Label(l_body, text="Prime p", font=SFM, bg=WHITE, fg=TEXT2).pack(anchor="w")
entry_p = styled_entry(l_body, "43", 18)
entry_p.pack(anchor="w", pady=(4, 12), ipady=6)

tk.Label(l_body, text="Prime q", font=SFM, bg=WHITE, fg=TEXT2).pack(anchor="w")
entry_q = styled_entry(l_body, "59", 18)
entry_q.pack(anchor="w", pady=(4, 12), ipady=6)

# Public Exponent (e) input
tk.Label(l_body, text="Public exponent (e)", font=SFM, bg=WHITE, fg=TEXT2).pack(anchor="w")
entry_e = styled_entry(l_body, "3", 18)
entry_e.pack(anchor="w", pady=(4, 12), ipady=6)

tk.Label(l_body, text="Message", font=SFM, bg=WHITE, fg=TEXT2).pack(anchor="w")
entry_msg = tk.Text(l_body, font=MONO, bg=WHITE, fg=TEXT, height=5,
                    insertbackground=BLUE, relief="flat",
                    highlightthickness=2, highlightbackground=CARD_BORDER,
                    highlightcolor=BLUE, width=30)
entry_msg.pack(fill="x", pady=(4, 0), ipady=4)
entry_msg.insert("1.0", "Stop!")
entry_msg.bind("<FocusIn>",
               lambda e: entry_msg.config(highlightbackground=BLUE, bg=BLUE_L))
entry_msg.bind("<FocusOut>",
               lambda e: entry_msg.config(highlightbackground=CARD_BORDER, bg=WHITE))

run_btn = tk.Button(l_body, text="Run RSA  ▶",
                    font=("Segoe UI", 13, "bold"),
                    bg=BLUE, fg=WHITE, activebackground=BLUE_D,
                    activeforeground=WHITE, relief="flat",
                    padx=0, pady=12, cursor="hand2", command=run_rsa,
                    bd=0, highlightthickness=0)
run_btn.pack(fill="x", pady=(15, 0))

# ================= RIGHT =================
right = card(main)
right.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
tk.Frame(right, bg=PURPLE, height=4).pack(fill="x")

r_hdr = tk.Frame(right, bg=WHITE)
r_hdr.pack(fill="x", padx=20, pady=(14, 0))
tk.Label(r_hdr, text="Results", font=SFH, bg=WHITE, fg=TEXT).pack(anchor="w")

result_canvas = tk.Canvas(right, bg=WHITE, highlightthickness=0, bd=0)
scrollbar = tk.Scrollbar(right, orient="vertical",
                          command=result_canvas.yview,
                          troughcolor=BG, bg=CARD_BORDER)
result_canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
result_canvas.pack(side="left", fill="both", expand=True,
                   padx=(20, 6), pady=(8, 14))

result_body = tk.Frame(result_canvas, bg=WHITE)
canvas_win = result_canvas.create_window((0, 0), window=result_body, anchor="nw")
result_body.bind("<Configure>", on_frame_configure)
result_canvas.bind("<Configure>", on_canvas_configure)

# Bind all three event types globally
root.bind_all("<MouseWheel>", _global_scroll)
root.bind_all("<Button-4>",   _global_scroll)
root.bind_all("<Button-5>",   _global_scroll)

show_placeholder()

# Status bar
sbar = tk.Frame(root, bg=WHITE, highlightthickness=1,
                highlightbackground=CARD_BORDER)
sbar.pack(fill="x", side="bottom")
sbar_in = tk.Frame(sbar, bg=WHITE)
sbar_in.pack(fill="x", padx=20, pady=6)
status_dot = tk.Label(sbar_in, text="●", font=SFS, bg=WHITE, fg=TEXT3)
status_dot.pack(side="left")
status_lbl = tk.Label(sbar_in, text="Ready.", font=SFS, bg=WHITE, fg=TEXT3)
status_lbl.pack(side="left", padx=(6, 0))

root.mainloop()