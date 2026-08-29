import tkinter as tk

root = tk.Tk()
root.title("지구 온도 낮추기 게임")
root.geometry("400x400")

earth_temp = 50.0 

temp_label = tk.Label(root, text=f"{earth_temp:.1f} °C", font=("Helvetica", 60), fg="red")
temp_label.pack(pady=50)

def cool_down():
    global earth_temp
    earth_temp -= 0.1 # 한 번 클릭할 때마다 0.1도씩 감소
    temp_label.config(text=f"{earth_temp:.1f} °C")

click_btn = tk.Button(root, text="얼음 붓기 (클릭!)", font=("Helvetica", 20), bg="lightblue", command=cool_down)
click_btn.pack(pady=20)

root.mainloop()

