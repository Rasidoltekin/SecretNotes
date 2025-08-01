from tkinter import *
from tkinter import messagebox
import base64


def encode(key,clear):
    enc=[]
    for i in range(len(clear)):
        key_c = key[i%len(key)]
        enc_c =chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key,enc):
    dec=[]
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i%len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "/".join(dec)



def save_and_encrypt_notes():
    title= title_entry.get()
    message= input_text.get("1.0",END)
    master_secret= master_secret_input.get()

    if len(title)==0 or len(message)==0 or len(master_secret)==0:
        messagebox.showinfo("Error","Please enter all fields")

    else:
        #encryption
        message_encrypted= encode(master_secret,message)

        try:
            with open("mysecret.txt","a") as data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        except FileNotFoundError:
            with open("mysecret.txt","a") as data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        finally:
            title_entry.delete(0, END)
            master_secret_input.delete(0, END)
            input_text.delete(1.0, END)

def decrypt_notes():
    message_encrypted= input_text.get("1.0",END)
    master_secret= master_secret_input.get()

    if len(message_encrypted)==0 or len(master_secret)==0:
        messagebox.showinfo("Error","Please enter all fields")
    else:
        try:
            decrypted_message= decode(master_secret,message_encrypted)
            input_text.delete("1.0", END)
            input_text.insert(1.0, decrypted_message)
        except:
            messagebox.showinfo("Error","Please enter encrypted text!")









FONT= ("Verdana",20,"normal")

window=Tk()
window.config(padx=30,pady=30)
window.title("Secret Notes")

photo=PhotoImage(file="indir.png")
photo_label=Label(image=photo)
photo_label.config(width=220,height=220)
photo_label.pack()


title_info_label=Label(text="Enter your title",font=FONT)
title_info_label.pack()

title_entry=Entry(width=50)
title_entry.pack()

imput_info_label=Label(text="Enter your secret",font=FONT)
imput_info_label.pack()

input_text=Text(width=40,height=20)
input_text.pack()

master_secret_label=Label(text="Enter master key",font=FONT)
master_secret_label.pack()

master_secret_input=Entry(width=40)
master_secret_input.pack()

save_buton=Button(text="Save & Encrypt",command=save_and_encrypt_notes)
save_buton.pack()

decrypt_buton=Button(text="Decrypt",command=decrypt_notes)
decrypt_buton.pack()



















window.mainloop()