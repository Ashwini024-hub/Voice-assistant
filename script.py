from tkinter import *
import string
import random
import pyperclip  # To copy password to clipboard

def generator():
    small_alphabets = string.ascii_lowercase
    capital_alphabets = string.ascii_uppercase
    numbers = string.digits
    special_characters = string.punctuation

    password_length = int(length_Box.get())
    passwordField.delete(0, END)  # Clear previous content

    if choice.get() == 1:  # Weak: Only letters
        all_chars = small_alphabets + capital_alphabets
    elif choice.get() == 2:  # Medium: Letters + numbers
        all_chars = small_alphabets + capital_alphabets + numbers
    elif choice.get() == 3:  # Strong: Letters + numbers + special characters
        all_chars = small_alphabets + capital_alphabets + numbers + special_characters
    else:
        all_chars = small_alphabets + capital_alphabets

    # Generate random password
    password = ''.join(random.choices(all_chars, k=password_length))
    passwordField.insert(0, password)

def copy():
    pyperclip.copy(passwordField.get())

# Create root window
root = Tk()
root.config(bg='gray20')

choice = IntVar()
font_style = ('Arial', 13, 'bold')

# Title Label
passwordLabel = Label(root, text='Password Generator', fg='white', bg='gray20', font=('Arial', 16))
passwordLabel.grid(row=0, column=0, columnspan=2, padx=20, pady=20)

# Radiobuttons
weakradioButton = Radiobutton(
    root, text='Weak', value=1, variable=choice,
    fg='white', bg='gray20', font=font_style, selectcolor='gray30'
)
weakradioButton.grid(row=1, column=0, sticky='w', padx=20, pady=5)

mediumradioButton = Radiobutton(
    root, text='Medium', value=2, variable=choice,
    fg='white', bg='gray20', font=font_style, selectcolor='gray30'
)
mediumradioButton.grid(row=2, column=0, sticky='w', padx=20, pady=5)

strongradioButton = Radiobutton(
    root, text='Strong', value=3, variable=choice,
    fg='white', bg='gray20', font=font_style, selectcolor='gray30'
)
strongradioButton.grid(row=3, column=0, sticky='w', padx=20, pady=5)

# Password Length
lengthwordLabel = Label(root, text='Password Length', font=font_style, bg='gray20', fg='white')
lengthwordLabel.grid(row=4, column=0, padx=20, pady=10)

length_Box = Spinbox(root, from_=5, to=18, width=5, font=font_style)
length_Box.grid(row=4, column=1, padx=20, pady=10)

# Generate Button
generateButton = Button(root, text='Generate', font=font_style, command=generator)
generateButton.grid(row=5, column=0, columnspan=2, pady=10)

# Password Entry Field
passwordField = Entry(root, width=25, bd=2, font=font_style)
passwordField.grid(row=6, column=0, columnspan=2, pady=10)

# Copy Button
copyButton = Button(root, text='Copy', font=font_style, command=copy)
copyButton.grid(row=7, column=0, columnspan=2, pady=10)

root.mainloop()






