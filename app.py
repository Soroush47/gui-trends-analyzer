import pandas as pd
from pytrends.request import TrendReq
import matplotlib.pyplot as plt

from tkinter import *
from tkinter import messagebox

win = Tk()
win.title("App")
win.configure(background="powder blue")
win.geometry("800x800")

trends = TrendReq()

def createCommonItems ():

    def firstMethod():
        if len(win.winfo_children()) > 5:
            result = messagebox.askyesno("Warning","Do you want to open\nnew method?", default= messagebox.NO)
            if result == True:
                clearWindow()
                showList1([])
        else: 
            showList1([])

    def secondMethod():
        if len(win.winfo_children()) > 5:
            result = messagebox.askyesno("Warning","Do you want to open\nnew method?", default= messagebox.NO)
            if result == True:
                clearWindow()
                trendingSearches()
        else: 
            trendingSearches()

    def thirdMethod():
        if len(win.winfo_children()) > 5:
            result = messagebox.askyesno("Warning","Do you want to open\nnew method?", default= messagebox.NO)
            if result == True:
                clearWindow()
                suggestions()
        else: 
            suggestions()

    lab = Label(
        win,
        text="Please choose a method.",
        font=('arial', 20, 'bold'), 
        fg="black", 
        bg="powder blue"
    ).place(x=30, y=30)

    lab0 = Label(
        win,
        text="API Methods :",
        font=('arial', 20, 'bold'),
        fg="black",
        bg="powder blue"
    ).place(x=80, y=120)

    btn1 = Button(
        win,
        text="1- Interest for Keywords by Region",
        padx=13,
        pady=13,
        bd=5,
        font=('arial', 12, 'bold'),
        fg="black",
        command= firstMethod
    ).place(x=30, y=200)
    
    btn2 = Button(
        win,
        text="2- Trending Searches in a Specific Country",
        padx=13,
        pady=13,
        bd=5,
        font=('arial', 12, 'bold'),
        fg="black",
        command=secondMethod
    ).place(x=30, y=300)

    btn3 = Button(
        win,
        text="3- Keyword Suggestions",
        padx=13,
        pady=13,
        bd=5,
        font=('arial', 12, 'bold'),
        fg="black",
        command=thirdMethod
    ).place(x=30, y=400)

    
# to clear the windos except three buttons of methods
def clearWindow(kwList=[],i=0):
    kwList.clear()
    j = 0
    for widget in win.winfo_children():
        if j > 4+i:
            widget.destroy()
        j+=1

# to show result of first method
def interest(kwList):

    clearWindow([], 7)

    lblInterestKw = Label(
        win,
        text="*** Interest for Keywords  ["+ ' , '.join(kwList) +"]  by Region ***",
        font=('arial', 12, 'bold'),
        fg="black",
        bg="powder blue"
    ).place(x=130,y=550)

    trends.build_payload(kw_list=kwList)
    data = trends.interest_by_region()
    data = data[(data != 0).all(1)]
    df = data.head()
    lblFirstResult = Label(
        win,
        text=df,
        font=('arial', 10, 'bold'),
        fg="black",
        bg="powder blue",
        justify="left"
    ).place(x=170,y=595)

    def handleShowPlot():
        showPlot(df, kwList) 
    
    btn = Button(win, text="chart", bg="darkgray", command=handleShowPlot).place(x=190,y=730)

def showPlot(df, kwList):
    df.reset_index().plot(x="geoName", y=kwList, figsize=(20,12), kind="bar")
    plt.show()

# function of second method
def trendingSearches():

    lblCountryName = Label(
        win,
        text="Please specify a country: ",
        font=('arial', 15, 'bold'),
        fg="black",
        bg="powder blue"
    ).place(x=475,y=300)
            
    ent = Entry(win, font=('arial', 12))
    ent.place(x=505,y=340)

    doneBtn = Button(
        win,
        text="Done",
        bg="light green",
        font=("arial",12),
        command=lambda: result(ent.get())
    ).place(x=570, y = 400)

    # to show result of second method
    def result(country):

        if ent.get() == "" or ent.get().isspace():
            return

        clearWindow([],4)

        lblCountryResult = Label(
            win,
            text="*** Trending Searches in "+ country.title() +" ***",
            font=('arial', 12, 'bold'),
            fg="black",
            bg="powder blue"
        ).place(x=130,y=500)

        data = trends.trending_searches(pn=country)

        lblResult = Label(
            win,
            text=data.head(10),
            font=('arial', 10, 'bold'),
            fg="black",
            bg="powder blue",
            justify="left"
        ).place(x=170,y=545)
            
    clearWinBtn = Button(
        win,
        text="Clear",
        font=("arial",12),
        command=clearWindow
    ).place(x=700, y=700)

# function of third method
def suggestions():
    
    lblKw = Label(
        win,
        text="Please enter the keyword: ",
        font=('arial', 15, 'bold'),
        fg="black",
        bg="powder blue"
    ).place(x=475,y=370)
            
    ent = Entry(win, font=('arial', 12))
    ent.place(x=505,y=410)

    doneBtn = Button(
        win,
        text="Done",
        bg="light green",
        font=("arial",12),
        command=lambda: result(ent.get())
    ).place(x=570, y = 450)

    # to show result of third method
    def result(k):

        if ent.get() == "" or ent.get().isspace():
            return

        clearWindow([],4)

        lblkwResult = Label(
            win,
            text="*** '"+ k +"' Keyword Suggestions ***",
            font=('arial', 12, 'bold'),
            fg="black",
            bg="powder blue"
        ).place(x=200,y=500)

        keywords = trends.suggestions(keyword=k)
        data = pd.DataFrame(keywords)

        lblResult = Label(
            win,
            text=data.head(),
            font=('arial', 10, 'bold'),
            fg="black",
            bg="powder blue",
            justify="left"
        ).place(x=170,y=545)
            
    clearWinBtn = Button(
        win,
        text="Clear",
        font=("arial",12),
        command=clearWindow
    ).place(x=700, y=700)

#inserting items in list_box
def insertElement(listBox, ent, kwList):
    if ent.get() != "" and not(ent.get().isspace()):
        kwList.append(ent.get())
        listBox.insert(END,ent.get())
            
    ent.delete(0,END)

#function to clear all the data in list_box
def clearBox(listBox, kwList):    
    kwList.clear()
    listBox.delete(0,END)

#function of first method
def showList1(kwList):
    listBox = Listbox(win)
    listBox.place(x=549,y=325)
    
    ent = Entry(win)
    ent.place(x=549,y=240)

    lblEnterKw = Label(
        win,
        text="Please enter keywords",
        font=('arial', 15, 'bold'),
        fg="black",
        bg="powder blue"
    ).place(x=500,y=200)

    sendBtn = Button(
        win,
        text="send to box",
        bg="khaki",
        command=lambda: insertElement(listBox, ent, kwList)
    ).place(x=575,y=265)
            
    clearBtn = Button(
        win,
        text="clear the box",
        bg="tomato",
        command=lambda: clearBox(listBox, kwList)
    ).place(x=573, y=295)
        
    doneBtn = Button(
        win,
        text="Done",
        bg="light green",
        command=lambda: interest(kwList)
    ).place(x=591, y = 500)

    clearWinBtn = Button(
        win,
        text="Clear",
        font=("arial",12),
        command=clearWindow
    ).place(x=700, y=700)
    
createCommonItems()

win.mainloop()