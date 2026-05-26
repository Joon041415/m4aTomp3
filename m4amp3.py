import tkinter as tk
from tkinter import filedialog, ttk, scrolledtext
import subprocess, threading, os, webbrowser
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()  # 바이너리 경로 직접 획득

def convert_one(src: Path, dst_dir: Path):
    dst = dst_dir / src.with_suffix(".mp3").name
    cmd = [
        FFMPEG, "-y",
        "-i", str(src),
        "-vn",
        "-acodec", "libmp3lame",
        "-b:a", "192k",
        str(dst)
    ]
    try:
        result = subprocess.run(cmd, capture_output=True)
        if result.returncode != 0:
            return dst, False, result.stderr.decode(errors="ignore")
        return dst, True, ""
    except Exception as e:
        return dst, False, str(e)

def pick_src(var):
    p = filedialog.askdirectory(title="M4A 폴더 선택")
    if p: var.set(p)

def pick_dst(var):
    p = filedialog.askdirectory(title="출력 폴더 선택")
    if p: var.set(p)

def log(txt_widget, msg):
    txt_widget.configure(state="normal")
    txt_widget.insert("end", msg + "\n")
    txt_widget.see("end")
    txt_widget.configure(state="disabled")

def run_batch(src_var, dst_var, recursive_var, workers_var, bar, btn, lbl, txt):
    src = Path(src_var.get().strip())
    dst = Path(dst_var.get().strip()) if dst_var.get().strip() else src / "converted"
    dst.mkdir(parents=True, exist_ok=True)

    glob  = src.rglob("*.m4a") if recursive_var.get() else src.glob("*.m4a")
    files = list(glob)

    if not files:
        log(txt, "변환할 .m4a 파일이 없습니다.")
        btn.config(state="normal")
        return

    total = len(files)

    root.after(0, lbl.config, {"text": f"0 / {total}"})
    root.after(0, bar.config, {"maximum": total, "value": 0})

    log(txt, f"{total}개 파일 변환 시작  →  {dst}")

    ok = fail = 0

    def task():
        nonlocal ok, fail

        with ThreadPoolExecutor(max_workers=int(workers_var.get())) as ex:
            futs = {ex.submit(convert_one, f, dst): f for f in files}

            done = 0

            for fut in as_completed(futs):
                d, success, err = fut.result()
                done += 1

                if success:
                    ok += 1
                    root.after(0, log, txt, f"[완료] {d.name}")
                else:
                    fail += 1
                    root.after(0, log, txt, f"[오류] {futs[fut].name}: {err}")

                root.after(0, bar.config, {"value": done})
                root.after(0, lbl.config, {"text": f"{done} / {total}"})

        root.after(0, log, txt, f"\n완료: 성공 {ok}  실패 {fail}")
        root.after(0, btn.config, {"state": "normal"})

    btn.config(state="disabled")
    threading.Thread(target=task, daemon=True).start()


# ---------------- GUI ----------------

root = tk.Tk()
root.title("M4A → MP4 배치 변환기")
root.resizable(False, False)

src_var       = tk.StringVar()
dst_var       = tk.StringVar()
recursive_var = tk.BooleanVar()
workers_var   = tk.StringVar(value="4")

p = dict(padx=10, pady=4)

tk.Label(root, text="입력 폴더").grid(row=0, column=0, sticky="w", **p)
tk.Entry(root, textvariable=src_var, width=40).grid(row=0, column=1, **p)
tk.Button(root, text="찾기", command=lambda: pick_src(src_var)).grid(row=0, column=2, **p)

tk.Label(root, text="출력 폴더").grid(row=1, column=0, sticky="w", **p)
tk.Entry(root, textvariable=dst_var, width=40).grid(row=1, column=1, **p)
tk.Button(root, text="찾기", command=lambda: pick_dst(dst_var)).grid(row=1, column=2, **p)

frm = tk.Frame(root)
frm.grid(row=2, column=0, columnspan=3, sticky="w", padx=10, pady=4)

tk.Checkbutton(frm, text="하위 폴더 포함", variable=recursive_var).pack(side="left")
tk.Label(frm, text="  병렬 수:").pack(side="left")
tk.Spinbox(frm, from_=1, to=16, textvariable=workers_var, width=4).pack(side="left")

bar = ttk.Progressbar(root, length=430, mode="determinate")
bar.grid(row=3, column=0, columnspan=2, padx=10, pady=6, sticky="ew")

lbl = tk.Label(root, text="0 / 0", width=8)
lbl.grid(row=3, column=2, padx=4)

txt = scrolledtext.ScrolledText(
    root,
    height=8,
    width=56,
    state="disabled",
    font=("Courier", 10)
)
txt.grid(row=4, column=0, columnspan=3, padx=10, pady=(0, 6))

btn = tk.Button(
    root,
    text="변환 시작",
    bg="#2563EB",
    fg="white",
    padx=14,
    pady=5,
    command=lambda: run_batch(
        src_var,
        dst_var,
        recursive_var,
        workers_var,
        bar,
        btn,
        lbl,
        txt
    )
)

btn.grid(row=5, column=0, columnspan=3, pady=(0, 8))


# ---------------- 하단 정보 ----------------

footer = tk.Frame(root)
footer.grid(row=6, column=0, columnspan=3, pady=(0, 10))

email_label = tk.Label(
    footer,
    text="Email: lotus031315@gmail.com",
    fg="blue",
    cursor="hand2"
)

email_label.pack()

email_label.bind(
    "<Button-1>",
    lambda e: webbrowser.open("mailto:lotus031315@gmail.com")
)

portfolio_label = tk.Label(
    footer,
    text="Portfolio: https://joon041415.github.io/",
    fg="blue",
    cursor="hand2"
)

portfolio_label.pack()

portfolio_label.bind(
    "<Button-1>",
    lambda e: webbrowser.open("https://joon041415.github.io/")
)

root.mainloop()
