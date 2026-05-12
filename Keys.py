#!/usr/bin/env python3

from flask import Flask, send_from_directory, abort, request
import os
from urllib.parse import quote
import hashlib

app = Flask(__name__)

# ===== CONFIG =====
BASE_FOLDER = "/storage/emulated/0" #set you folder path here 
TOOLS_FOLDER = BASE_FOLDER

# 🔐 PASSWORD SETTINGS
PASSWORD_PROTECTION = True 
PROTECTED_FOLDER_NAME = "Secure"#change it to your folder name

# ✅ YOUR MD5 HASH (defult password = Uteast0)
PASSWORD_HASH = "07687100a4235c054d991e0c795c59d7"
# ==================

# ---------- BANNER ----------
BANNER = """
╔══════════════════════════════════════╗
║           🔐 KEYSSS UI 🔐            ║
║     ⚡ Folder Browser Interface      ║
╠══════════════════════════════════════╣
║ 👑 Author : UTEAST                  ║
║ 🌐 GitHub : github.com/UTEAST       ║
╚══════════════════════════════════════╝
"""

# ---------- STYLE ----------
STYLE = """
<style>
body { background:#0f0f0f; color:#eaeaea; font-family: monospace; margin:15px; }
a { color:#00ffaa; text-decoration:none; }
ul { list-style:none; padding:0; }

/* ✅ FIXED ALIGNMENT */
li {
    padding:6px 0;
    display:flex;
    justify-content:space-between;
    align-items:center;
}

.file-left {
    display:flex;
    align-items:center;
    gap:8px;
}

.banner { color:#00ffaa; border:1px solid #00ffaa; padding:10px; }

button {
    background:#111;
    color:#00ffaa;
    border:1px solid #00ffaa;
    padding:3px 8px;
    cursor:pointer;
    min-width:40px;
}

input { background:#000; color:#00ffaa; border:1px solid #00ffaa; padding:5px; }
</style>

<script>
function copyToClipboard(url) {
    navigator.clipboard.writeText(url);
    alert("Copied: " + url);
}
</script>
"""

# ---------- ICON SYSTEM ----------
def file_icon(f):
    ext = f.lower().split(".")[-1]

    icons = {
        "jpg":"🖼️","jpeg":"🖼️","png":"🖼️","gif":"🖼️","webp":"🖼️","bmp":"🖼️",
        "mp4":"🎬","mkv":"🎬","avi":"🎬","mov":"🎬","webm":"🎬",
        "mp3":"🎵","wav":"🎵","aac":"🎵","flac":"🎵","ogg":"🎵",
        "zip":"🗜️","rar":"🗜️","7z":"🗜️","tar":"🗜️","gz":"🗜️",
        "py":"💻","js":"💻","html":"🌐","css":"🎨","java":"☕","cpp":"💻","c":"💻",
        "txt":"📝","md":"📝","pdf":"📕","doc":"📄","docx":"📄",
        "apk":"📱","exe":"⚙️","sh":"⚙️",
    }
    return icons.get(ext, "📄")

# ---------- PASSWORD PAGE ----------
def password_page(path, error=""):
    return f"""
    {STYLE}
    <pre class='banner'>{BANNER}</pre>
    <h3>🔒 Restricted Folder</h3>
    <form method="post">
        <input type="password" name="password" placeholder="Enter password"/>
        <button type="submit">Unlock</button>
    </form>
    <p style='color:red;'>{error}</p>
    """

# ---------- ROUTE ----------
@app.route("/", defaults={"subpath": ""}, methods=["GET","POST"])
@app.route("/<path:subpath>", methods=["GET","POST"])
def browse(subpath):

    safe_sub = os.path.normpath(subpath)
    folder_path = os.path.join(TOOLS_FOLDER, safe_sub)

    abs_folder = os.path.abspath(folder_path)
    abs_base = os.path.abspath(BASE_FOLDER)

    if not abs_folder.startswith(abs_base):
        abort(403)

    if not os.path.exists(abs_folder):
        return STYLE + "<pre class='banner'>" + BANNER + "</pre><p>Not found</p>"

    # 🔐 PASSWORD CHECK
    if PASSWORD_PROTECTION and PROTECTED_FOLDER_NAME in safe_sub:
        if request.method == "POST":
            pwd = request.form.get("password","")
            if hashlib.md5(pwd.encode()).hexdigest() != PASSWORD_HASH:
                return password_page(subpath, "❌ Wrong password")
        else:
            return password_page(subpath)

    items = sorted(os.listdir(abs_folder))
    html = "<ul>"

    for item in items:
        item_path = os.path.join(abs_folder, item)
        next_path = os.path.join(safe_sub, item)
        safe_path = quote(next_path.replace("\\","/"))

        if os.path.isdir(item_path):
            html += f"""
            <li>
                <div class="file-left">
                    <span>📁</span>
                    <a href='/{safe_path}'>{item}</a>
                </div>
            </li>
            """
        else:
            url = f"http://127.0.0.1:8080/download/{safe_path}"
            html += f"""
            <li>
                <div class="file-left">
                    <span>{file_icon(item)}</span>
                    <a href='/download/{safe_path}'>{item}</a>
                </div>
                <button onclick="copyToClipboard('{url}')">Copy URL</button>
            </li>
            """

    html += "</ul>"

    return STYLE + f"<pre class='banner'>{BANNER}</pre>" + html


# ---------- DOWNLOAD ----------
@app.route("/download/<path:filename>")
def download(filename):
    full = os.path.join(TOOLS_FOLDER, filename)

    if not os.path.exists(full):
        return "Not found"

    return send_from_directory(os.path.dirname(full), os.path.basename(full), as_attachment=True)


# ---------- RUN ----------
if __name__ == "__main__":
    print(BANNER)
    app.run(host="0.0.0.0", port=8080)