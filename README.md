# KEYSS
Secure Flask file server with password-protected folders, MD5 authentication, and clean UI.

## 🔐 KEYSSS File Server

«⚡ Simple. Fast. Powerful file server with password-protected folders.»

---

## 🚀 One-Line Install (Global)
```bash
git clone https://github.com/UTEAST/Keyss.git && cd Keyss && pip install flask && chmod +x keyss && mv keyss $PREFIX/bin/
```
---

## 📁 Change Main Directory

Open the editor 
```bash
nano Keys.py
```
Then change the directory path:

Default-

BASE_FOLDER = "/storage/emulated/0/"

Change it to your folder's path 

Example:

BASE_FOLDER = "/sdcard/Download"

---

## ▶️ Start Server
```
keyss
```
Then open:

http://127.0.0.1:8080

---

## 📦 Features

- 🔐 Password protected folders
- 📁 Clean file browser UI
- 📋 Copy download links
- 🎨 File icons (images, videos, code, etc.)
- ⚙️ Easy configuration
- 📱 Works in Termux / Linux

---

## 🔐 Change Password (Tutorial)

Default password is — "Uteast0"

---

⚠️ Important

This project does not store normal passwords ❌
It uses MD5 hash encryption 🔐

---

🛠️ Step 1: Install md5hasherut

Run:
```bash
git clone https://github.com/UTEAST/Md5hasherut.git && chmod +x Md5hasherut/md5hashgen.py && mv Md5hasherut/md5hashgen.py $PREFIX/bin/md5hasher && rm -rf Md5hasherut
```
---

⚡ Step 2: Generate Your Password Hash
Paste📋:
```bash
md5hasher
```
Enter your password → it will output MD5 hash.

---

📌 Step 3: Update in Code

Open config:

nano Keys.py

Find:

PASSWORD_HASH = "07687100a4235c054d991e0c795c59d7"

Replace with your new hash.

---

✅ Done

Your new password is now active 🔐

---



---
## 🔐Change Protected Folder
Open the editor 
```badh
nano Keys.py
```
change the default folder name to your folders name 

Default:

PROTECTED_FOLDER_NAME = "secret"

Example:

PROTECTED_FOLDER_NAME = "private"

---

⚙️ Enable / Disable Protection

PASSWORD_PROTECTION = True

Disable:

PASSWORD_PROTECTION = False

---

📸 Preview

📁 folder
🖼️ image.png        📋
🎬 movie.mp4        📋
📄 file.txt         📋

---

## 👑 Author

@UTEAST
https://github.com/UTEAST

---

⭐ Support

- Star ⭐
- Fork 🍴
- Share 🔥

---

💀 Notes

- MD5 used for simplicity
- Not for high-security production use

---

«⚡ Built clean. Built fast. Built by UTEAST.»
