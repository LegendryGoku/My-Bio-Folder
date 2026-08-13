# ================================
# MY BIO CARD
# ================================
# Topics:
# Tkinter Window | Labels | Buttons
# Entry | Text | Frame | Grid

from tkinter import *

# --------------------------------
# PART 1 - CREATE WINDOW
# --------------------------------

window = Tk()
window.title("My Bio Card")
window.geometry("450x450")
window.config(bg="lightblue")


# --------------------------------
# PART 2 - CREATE FRAME
# --------------------------------

box = Frame(window, bg="white", padx=20, pady=20)
box.grid(row=0, column=0, padx=30, pady=25)


# --------------------------------
# PART 3 - TITLE AND LABELS
# --------------------------------

heading = Label(
    box,
    text="MY BIO CARD",
    font=("Arial", 18, "bold"),
    bg="darkblue",
    fg="white",
    width=25
)
heading.grid(row=0, column=0, columnspan=2, pady=10)

Label(box, text="Your Name:", bg="white").grid(
    row=1, column=0, sticky="w", pady=6
)

Label(box, text="Your Age:", bg="white").grid(
    row=2, column=0, sticky="w", pady=6
)

Label(box, text="Favourite Hobby:", bg="white").grid(
    row=3, column=0, sticky="w", pady=6
)

Label(box, text="Tell Me About You:", bg="white").grid(
    row=4, column=0, sticky="nw", pady=6
)


# --------------------------------
# PART 4 - INPUT BOXES
# --------------------------------

name_box = Entry(box, width=28)
name_box.grid(row=1, column=1, pady=6)

age_box = Entry(box, width=28)
age_box.grid(row=2, column=1, pady=6)

hobby_box = Entry(box, width=28)
hobby_box.grid(row=3, column=1, pady=6)

about_box = Text(box, width=21, height=5)
about_box.grid(row=4, column=1, pady=6)


# --------------------------------
# PART 5 - FUNCTION
# --------------------------------

def create_bio():
    person_name = name_box.get()
    person_age = age_box.get()
    person_hobby = hobby_box.get()
    person_about = about_box.get("1.0", END).strip()

    output.config(
        text="Hello, " + person_name + "!\n"
             "Age: " + person_age + "\n"
             "Hobby: " + person_hobby + "\n"
             "About: " + person_about
    )


# --------------------------------
# PART 6 - BUTTON
# --------------------------------

show_button = Button(
    box,
    text="CREATE MY BIO",
    bg="darkblue",
    fg="white",
    font=("Arial", 11, "bold"),
    command=create_bio
)
show_button.grid(row=5, column=0, columnspan=2, pady=15)


# --------------------------------
# PART 7 - OUTPUT
# --------------------------------

output = Label(
    box,
    text="Fill in your details above!",
    bg="lightyellow",
    width=35,
    height=5,
    wraplength=300,
    justify="left"
)
output.grid(row=6, column=0, columnspan=2, pady=10)


# --------------------------------
# PART 8 - START PROGRAM
# --------------------------------

window.mainloop()
