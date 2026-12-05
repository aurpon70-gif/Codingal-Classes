import threading, time, tkinter as tk, warnings
import numpy as np
from PIL import Image, ImageDraw
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

DATA_FILE = "doodles_15.npz"      # or "doodles_5.npz"
DOODLES_PER_KIND = 2400           # try 10, 100, 2400
NEURONS = 256                     # try 16, 64, 256
ROUNDS = 20                       # how many times it practises on all the doodles
USE_BAD_DATA = False              # True: half the cats are labelled "star"
warnings.filterwarnings("ignore")   # sklearn warns when it stops after ROUNDS

data = np.load(DATA_FILE)
pictures, labels = data["pictures"], data["labels"]
kinds = sorted(set(labels))
print(f"Doodle 0 ({labels[0]}) is 28 x 28 numbers:")
print("\n".join("".join("#" if n > 128 else "." for n in row) for row in pictures[0]))

window = tk.Tk()
window.title("Doodle Guesser")
window.geometry("1280x720")
window.resizable(False, False)
def place(widget, x, y, width, height):
    widget.place(x=x, y=y, width=width, height=height)
    return widget

canvas = place(tk.Canvas(window, bg="white"), 16, 16, 864, 688)
status = place(tk.Label(window, font=("Arial", 20), wraplength=350, justify="left", anchor="nw"), 912, 16, 352, 150)
guesses = place(tk.Label(window, font=("Arial", 15), justify="left", anchor="nw"), 912, 176, 352, 90)
place(tk.Label(window, font=("Arial", 12), wraplength=350, justify="left", anchor="nw",
               text=f"I know {len(kinds)} kinds:\n{', '.join(kinds)}\n\nTip: draw big and fill the board, like most people do."),
      912, 340, 352, 364)
model, strokes, ready, busy = None, [], "", ""

def animate(step=0):
    if busy:
        status.config(text=busy + "." * (step % 12 + 1))
    window.after(250, animate, step + 1)

def train():
    global model, ready, busy
    rows = (pictures.reshape(len(pictures), -1) / 255).astype(np.float32)
    print("Row 10 of doodle 0, first 10 numbers:", rows[0][10 * 28:10 * 28 + 10].round(2))
    train_x, test_x, train_y, test_y = train_test_split(rows, labels, test_size=0.2, random_state=0, stratify=labels)
    keep = np.concatenate([np.where(train_y == kind)[0][:DOODLES_PER_KIND] for kind in kinds])
    train_x, train_y = train_x[keep], train_y[keep]
    if USE_BAD_DATA:
        cats = np.where(train_y == "cat")[0]
        train_y[cats[: len(cats) // 2]] = "star"
    busy, start = f"Training a neural network on {len(train_x)} doodles", time.time()
    trained = MLPClassifier(hidden_layer_sizes=(NEURONS,), max_iter=ROUNDS, batch_size=256,
                            learning_rate_init=0.002, random_state=0).fit(train_x, train_y)
    right = trained.predict(test_x) == test_y
    ready = f"Trained on {len(train_x)} doodles in {time.time() - start:.1f} s.\nRight on {right.mean():.0%} of new doodles. Draw!"
    print("Right for each kind:", ", ".join(f"{kind} {right[test_y == kind].mean():.0%}" for kind in kinds))
    model, busy = trained, ""
    window.after(0, clear)

def guess():
    global busy
    xs, ys = [x for s in strokes for x, y in s], [y for s in strokes for x, y in s]
    left, top, image = min(xs), min(ys), Image.new("L", (256, 256), 0)
    size = max(max(xs) - left, max(ys) - top, 1)
    for s in strokes:
        points = [(16 + (x - left) * 224 / size, 16 + (y - top) * 224 / size) for x, y in s]
        ImageDraw.Draw(image).line(points * 2 if len(points) == 1 else points, fill=255, width=14, joint="curve")
    chances = model.predict_proba([np.array(image.resize((28, 28), Image.LANCZOS)).reshape(-1) / 255])[0]
    top3, busy = chances.argsort()[::-1][:3], ""
    status.config(text=f"I think it is:\n{model.classes_[top3[0]]}  ({chances[top3[0]]:.0%} sure)")
    guesses.config(text="\n".join(f"{model.classes_[i]}  {chances[i]:.0%}" for i in top3))

def continue_stroke(event):
    canvas.create_line(*strokes[-1][-1], event.x, event.y, width=7)
    strokes[-1].append((event.x, event.y))

def finish_stroke(event):
    global busy
    if model is not None:
        busy = "Analyzing"
        status.config(text="Analyzing.")
        guesses.config(text="")
        window.after(700, guess)

def clear():
    strokes.clear()
    canvas.delete("all")
    guesses.config(text="")
    status.config(text=ready or status.cget("text"))

canvas.bind("<Button-1>", lambda event: strokes.append([(event.x, event.y)]))
canvas.bind("<B1-Motion>", continue_stroke)
canvas.bind("<ButtonRelease-1>", finish_stroke)
place(tk.Button(window, text="Clear", font=("Arial", 16), command=clear), 912, 276, 160, 44)
threading.Thread(target=train, daemon=True).start()
animate()
window.mainloop()