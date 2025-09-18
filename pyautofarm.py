import tkinter as tk
from tkinter import messagebox
import pyautogui
import time
import threading
import keyboard
import signal
import sys

stop_flag = False  # global flag to stop loop safely


def farming_task(punches, loops, block_coords, farmable_coord, punch_tool_coord, status_label, start_button):
    global stop_flag
    status_label.config(text="⏳ Starting in 3 seconds... (Press Q to stop)", fg="orange")
    for i in range(3, 0, -1):
        if stop_flag or keyboard.is_pressed('q'):
            status_label.config(text="🛑 Cancelled before start.", fg="red")
            start_button.config(state="normal")
            return
        time.sleep(1)

    loop_count = 0
    while not stop_flag:
        loop_count += 1
        status_label.config(text=f"🔄 Running loop {loop_count}...", fg="green")
        root.update()

        # Step 1: Punch blocks
        for x, y in block_coords:
            for i in range(punches):
                if stop_flag or keyboard.is_pressed('q'):
                    status_label.config(text="🛑 Stopped by user.", fg="red")
                    start_button.config(state="normal")
                    return
                pyautogui.click(x, y)
                time.sleep(0.1)

        # Step 2: Select farmable
        pyautogui.click(farmable_coord[0], farmable_coord[1])
        time.sleep(0.3)

        # Step 3: Place farmable
        for x, y in block_coords:
            if stop_flag or keyboard.is_pressed('q'):
                status_label.config(text="🛑 Stopped while planting.", fg="red")
                start_button.config(state="normal")
                return
            pyautogui.click(x, y)
            time.sleep(0.1)

        # Step 4: Switch back to punch tool (ready for next loop)
        pyautogui.click(punch_tool_coord[0], punch_tool_coord[1])
        time.sleep(0.2)

        if loops != 0 and loop_count >= loops:
            status_label.config(text="✅ Farming completed!", fg="blue")
            messagebox.showinfo("Done", "Farming process completed!")
            break

    start_button.config(state="normal")


def start_farming():
    global stop_flag
    stop_flag = False

    try:
        punches = int(entry_punches.get())
        loops = int(entry_loops.get())
    except ValueError:
        messagebox.showerror("Error", "Punches and loops must be numbers")
        return

    try:
        coords_text = text_coords.get("1.0", tk.END).strip()
        block_coords = []
        for line in coords_text.splitlines():
            x, y = map(int, line.split())
            block_coords.append((x, y))
        farmable_coord = tuple(map(int, entry_farmable.get().split()))
        punch_tool_coord = tuple(map(int, entry_punch_tool.get().split()))
    except:
        messagebox.showerror("Error", "Invalid coordinates format")
        return

    start_button.config(state="disabled")
    threading.Thread(
        target=farming_task,
        args=(punches, loops, block_coords, farmable_coord, punch_tool_coord, status_label, start_button),
        daemon=True
    ).start()


def stop_farming():
    global stop_flag
    stop_flag = True
    status_label.config(text="🛑 Stop signal sent, finishing current step...", fg="red")
    start_button.config(state="normal")


def on_closing():
    stop_farming()
    root.destroy()


def signal_handler(sig, frame):
    global stop_flag
    stop_flag = True
    print("\n[STOP] Ctrl+C detected. Stopping safely...")
    try:
        root.quit()
    except:
        sys.exit(0)


signal.signal(signal.SIGINT, signal_handler)

# --- GUI Setup ---
root = tk.Tk()
root.title("Growtopia Auto Farm (Research)")

title_label = tk.Label(root, text="🌱 Growtopia Auto Farm Tool", font=("Arial", 14, "bold"))
title_label.grid(row=0, column=0, columnspan=2, pady=(5, 0))

desc_label = tk.Label(root, text="Automatically punch, plant, and reselect punch tool.\nPress Q anytime to stop safely.",
                      font=("Arial", 10))
desc_label.grid(row=1, column=0, columnspan=2, pady=(0, 10))

tk.Label(root, text="Punches per Coordinate:").grid(row=2, column=0, sticky="w")
entry_punches = tk.Entry(root)
entry_punches.insert(0, "8")
entry_punches.grid(row=2, column=1)

tk.Label(root, text="Number of Loops (0 = infinite):").grid(row=3, column=0, sticky="w")
entry_loops = tk.Entry(root)
entry_loops.insert(0, "0")
entry_loops.grid(row=3, column=1)

tk.Label(root, text="Block Coordinates (x y per line):").grid(row=4, column=0, sticky="nw")
text_coords = tk.Text(root, height=6, width=20)
text_coords.insert("1.0", "738 419\n817 414\n912 423\n980 412\n1064 416\n1147 415")
text_coords.grid(row=4, column=1)

tk.Label(root, text="Farmable Select Coordinate (x y):").grid(row=5, column=0, sticky="w")
entry_farmable = tk.Entry(root)
entry_farmable.insert(0, "1147 1023")
entry_farmable.grid(row=5, column=1)

tk.Label(root, text="Punch Tool Coordinate (x y):").grid(row=6, column=0, sticky="w")
entry_punch_tool = tk.Entry(root)
entry_punch_tool.insert(0, "791 991")
entry_punch_tool.grid(row=6, column=1)

start_button = tk.Button(root, text="▶ Start Farming", command=start_farming, bg="green", fg="white")
start_button.grid(row=7, column=0, pady=10)

stop_button = tk.Button(root, text="⏹ Stop Farming", command=stop_farming, bg="red", fg="white")
stop_button.grid(row=7, column=1, pady=10)

status_label = tk.Label(root, text="🟡 Idle - ready to start", fg="gray", font=("Arial", 10))
status_label.grid(row=8, column=0, columnspan=2, pady=(5, 10))

root.protocol("WM_DELETE_WINDOW", on_closing)

root.mainloop()
