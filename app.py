from tkinter import*
import webbrowser
def open_youtube():
    webbrowser.open('https://www.youtube.com')
window= Tk()



window.title('My Application')
window.geometry('400x300')
window.minsize(720,480)
window.config(background='#41B77f')

Frame=Frame(window, bg='#41B77f')
window.iconbitmap('images.ico')

label_title = Label(Frame, text='Bienvenu sur l appli', font=('courrier', 40), bg='#41B77f', fg='white')
label_title.pack()

label_subtitle = Label(Frame, text='Hey, c Birane ', font=('courrier', 25), bg='#41B77f', fg='white')
label_subtitle.pack()

yt_button = Button(Frame, text='Ouvrir Youtube', font=('courrier', 20), bg='white', fg='#41B77f', command=open_youtube)
yt_button.pack(pady=25,fill=X)

Frame.pack(expand=True)
window.mainloop()