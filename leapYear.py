from tkinter import*
from tkinter import ttk
import tkinter as tk
import pyttsx3
from tkinter import messagebox
engine = pyttsx3.init()
engine.setProperty('rate',150)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
def leapget():
    def speakfun():
        Speaktext = ResultText.get(1.0, END).strip() #removes the whitespace and all other tabs
        if Speaktext:
            engine.say(Speaktext)
            engine.runAndWait()
    yearMsg = yearText.get(1.0, END).strip()  # Removes trailing new line
    if len(yearMsg)!=4:  # Minimum length is 5
        messagebox.showwarning("Input Error", "Minimum length is 4 characters!")
        return
    if not yearMsg.isdigit():
        ResultText.delete(1.0, END)
        ResultText.insert(END, "Please Enter valid year.")
        return
    yearMsg=int(yearMsg)
    if not yearMsg:
        ResultText.delete(1.0, END)
        ResultText.insert(END, "Please enter year to check leap Year.")
        return
    
    
    try:
        ResultText.delete(1.0, END)
        if((yearMsg%4==0)and(yearMsg%100!=0))or(yearMsg%400==0): 
            ResultText.insert(END, "Leap Year")
        else:
            ResultText.insert(END, "Not Leap Year")
        ResultText.update_idletasks()
        speakfun()
    except Exception as e:
        ResultText.delete(1.0, END)
        ResultText.insert(END, f"Error: {str(e)}")
root=tk.Tk()
root.config(bg='white')
root.geometry("500x800+500+50")
root.title('LEAP YEAR')
root.resizable(True,True)
root.minsize(500,850)

headingLbl=tk.Label(root,text="Calender",font=("Algerian",30,"bold"),fg='black',bg="white")
headingLbl.place(relx=0.5,y=20,anchor="center")

frame1 = tk.Frame(root,height=7,bg='white')
frame1.pack( fill="x",padx=10,pady=60) 

yearLabel=tk.Label(frame1,text='Year',font=('Arial',20,'bold'),fg='black',bg='white')
yearLabel.pack(side="top", anchor="nw", padx=10, pady=5)

leapButton=Button(frame1,text='Check',relief=RAISED,height=1,width=5,bg='grey',fg='white',font=("Arial",15,"bold"),command=leapget)
leapButton.place(relx=0.7, rely=0.5,anchor="nw")

yearText=tk.Text(frame1,height=2,width=8,bd=5,relief="ridge",wrap=WORD,font=('Arial',15,'bold'))
yearText.pack(padx=5,pady=5,anchor="w")


frame2 = tk.Frame(root,height=7,bg='white')
frame2.pack( fill="x",padx=10,pady=75) 

ResultLabel=tk.Label(frame2,text='Result',font=('Arial',20,'bold'),fg='black',bg='white')
ResultLabel.pack(side="top", anchor="nw", padx=10, pady=5)

ResultText=tk.Text(frame2,height=3,bd=5,relief="ridge",wrap=WORD,font=('Arial',25,'bold'))
ResultText.pack(fill='x',expand=True)

root.mainloop()