import tkinter as tk

root = tk.Tk()
root.title("지구 온도 낮추기 게임")
root.geometry("400x500")

earth_temp = 50.0
eco_points = 0
auto_coolers = 0 

temp_label = tk.Label(root, text=f"{earth_temp:.1f} °C", font=("Helvetica", 60), fg="red")
temp_label.pack(pady=20)

point_label = tk.Label(root, text=f"포인트: {eco_points}", font=("Helvetica", 20))
point_label.pack(pady=10)

def cool_down():
    global earth_temp, eco_points
    earth_temp -= 0.1
    eco_points += 1
    update_ui()

click_btn = tk.Button(root, text="얼음 붓기 (클릭!)", font=("Helvetica", 20), bg="lightblue", command=cool_down)
click_btn.pack(pady=20)

def buy_cooler():
    global eco_points, auto_coolers
    if eco_points >= 20:
        eco_points -= 20
        auto_coolers += 1
        buy_btn.config(text=f"풍력 발전기 구매 (보유:{auto_coolers})")
        update_ui()

buy_btn = tk.Button(root, text="풍력 발전기 구매 (20P)", font=("Helvetica", 15), bg="lightgreen", command=buy_cooler)
buy_btn.pack(pady=20)

def update_ui():
    temp_label.config(text=f"{earth_temp:.1f} °C")
    point_label.config(text=f"포인트: {eco_points}")

# 1초(1000ms)마다 온도를 자동으로 깎는 타이머 루프
def auto_cooling_loop():
    global earth_temp
    if auto_coolers > 0:
        earth_temp -= (0.5 * auto_coolers)
        update_ui()
    root.after(1000, auto_cooling_loop)

auto_cooling_loop()
root.mainloop()

