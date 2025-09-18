# 🌱 Growtopia Auto Farm Tool (Research)

This is a Python-based automation tool that simulates punching, planting, and switching tools in **Growtopia**.  
It uses `pyautogui` to click on specific coordinates provided by the user.

---

## 📌 Features
- ✅ Punch each coordinate a configurable number of times  
- ✅ Automatically plant farmables on each coordinate  
- ✅ Reselect punch tool after planting (ready for next loop)  
- ✅ Supports **infinite loops** (set loop count = `0`)  
- ✅ Hotkey **Q** to stop at any time safely  
- ✅ GUI interface — no console needed  
- ✅ Safe shutdown with Ctrl + C  

---

## 📦 Requirements
Make sure you have Python 3.8+ installed.  
Install dependencies with:

```bash
pip install pyautogui keyboard
