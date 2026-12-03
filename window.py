import tkinter as tk


root = tk.Tk()
root.title("Помодоро")
label = tk.Label(root, text="Нажмите", font=("Arial", 60))
label.pack()


seconds_in_minute = 1
work_minutes = 25
rest_minutes = 5
job = {"id": None}


def format_time(total_seconds):
    minute = total_seconds // 60
    sec = total_seconds % 60
    return f"{minute:02}:{sec:02}"


def go_down(timer, phase):
    line = format_time(timer)
    label.config(text=f"{line} {phase}")
    if timer > 0:
        job["id"] = root.after(1000, go_down, timer - 1, phase)
    else:
        if phase == 'Работа':
            phase = 'Отдых'
            job["id"] = root.after(
                1000, go_down, rest_minutes * seconds_in_minute - 1, phase
                )
        else:
            phase = 'Работа'
            job["id"] = root.after(
                1000, go_down, work_minutes * seconds_in_minute - 1, phase
                )


def start():
    go_down(work_minutes * seconds_in_minute, 'Работа')
    button_start.config(state="disabled")


def reset():
    if job["id"] is not None:
        root.after_cancel(job["id"])
        label.config(text="Нажмите")
        button_start.config(state="normal")
    else:
        label.config(text="Отсчет не начался")


button_start = tk.Button(root, text="Старт", command=start)
button_reset = tk.Button(root, text="Сброс", command=reset)
button_start.pack()
button_reset.pack()
root.mainloop()
