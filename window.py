import sys   
import pytesseract
import re
import pandas as pd
import tkinter as tk
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import csv
import random
import time
import datetime
import os
import numpy as np
from tkinter import messagebox
import mysql.connector
import cv2 
from PIL import Image, ImageTk

from tkinter import filedialog as fd

class pan_card:
    TESSERACT_PATH = r'C:\\Program Files\\Tesseract-OCR\\tesseract.exe'
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

    def __init__(self,root):
        self.root = root
        self.root.title("Welcome to InfoDesk")
        self.root.geometry("1540x800+0+0")
        self.pan_no = ''
        self.name = ''

        self.PAN_EXTRACTION()
        print(self.fetch_data(self.pan_no,self.name))
#___________________ Main Window _____________________________________________
    def PAN_EXTRACTION(self):
        Dataframe=Frame(self.root,bd=25,relief=RIDGE,bg="violet")
        Dataframe.place(x=230,y=0,widt=1100,height=700)
        self.root.title("PAN CARD INFORMATION EXTRACTION")
        lbltitle=Label(Dataframe,bd=5,relief="raised",text="PAN CARD EXTRACTION",fg="red",bg="violet",font=("times new roman",40,"bold"))
        lbltitle.place(x=200,y=13)
    
    #================== Data Frame =======================
        
        DataframeLeft=LabelFrame(self.root,bd=10,relief=RIDGE,bg="violet",padx=10,fg="blue",
                                 font=("arial",30,"bold"),text="Project Information")
        DataframeLeft.place(x=300,y=130,width=980,height=350)
    
    
    
    
    #=============== Lables ===========================
    
        lbl1=Label(DataframeLeft,text=("Project Title: Data Extraction From PAN Card Images"),font=("arial",12,"bold"),padx=2,pady=6,bg="violet")
        lbl1.grid(row=0,column=0,sticky=W)
        lbl1=Label(DataframeLeft,text=("Projected By: Namdev Phad"),font=("arial",12,"bold"),padx=2,pady=6,bg="violet")
        lbl1.grid(row=1,column=0,sticky=W)
        lbl1=Label(DataframeLeft,text=("Project Description: This project is used to extract the information from PAN Card Images"),font=("arial",12,"bold"),padx=2,pady=6,bg="violet")
        lbl1.grid(row=2,column=0,sticky=W)
        lbl1=Label(DataframeLeft,text=("Contact Information: For any inquiries, please reach out to phadnamdev8010@gmail.com."),font=("arial",12,"bold"),padx=2,pady=6,bg="violet")
        lbl1.grid(row=3,column=0,sticky=W,)
    
       #================= Button ===========================
        #====================Buttons Frame ============================
        Buttonframe1=Frame(self.root,relief=FLAT,bg="dark red")
        Buttonframe1.place(x=300,y=500,width=200,height=70)
        Buttonframe2=Frame(self.root,relief=RIDGE,bg="dark red")
        Buttonframe2.place(x=550,y=500,width=200,height=70)
        Buttonframe3=Frame(self.root,relief=FLAT,bg="dark red")
        Buttonframe3.place(x=800,y=500,width=200,height=70)
        Buttonframe4=Frame(self.root,relief=FLAT,bg="dark red")
        Buttonframe4.place(x=1050,y=500,width=200,height=70)

        btnsingle = Button(Buttonframe1, text="Single PAN", bg="red", fg="white", font=("arial", 13, "bold"), width=20, height=3)
        btnsingle.grid(row=0, column=1, sticky='w')
        btnsingle.bind("<Enter>", lambda e: self.on_enter(btnsingle))
        btnsingle.bind("<Leave>", lambda e: self.on_leave(btnsingle))
        btnsingle.bind("<Button-1>", lambda e: self.single_pan())  # Bind left mouse button click

        btnmultiple = Button(Buttonframe2, text="Multiple PAN", bg="red", fg="white", font=("arial", 13, "bold"), width=20, height=3)
        btnmultiple.grid(row=0, column=2, sticky='w')
        btnmultiple.bind("<Enter>", lambda e: self.on_enter(btnmultiple))
        btnmultiple.bind("<Leave>", lambda e: self.on_leave(btnmultiple))
        btnmultiple.bind("<Button-1>", lambda e: self.multiple_pan())  # Bind left mouse button click

        btnshow = Button(Buttonframe3, text="Show Details", bg="red", fg="white", font=("arial", 13, "bold"), width=20, height=3)
        btnshow.grid(row=0, column=1, sticky='w')
        btnshow.bind("<Enter>", lambda e: self.on_enter(btnshow))
        btnshow.bind("<Leave>", lambda e: self.on_leave(btnshow))
        btnshow.bind("<Button-1>", lambda e: self.show_data(self.pan_no,self.name))  # Bind left mouse button click

        btnquite = Button(Buttonframe4, text="Quit", bg="red", fg="white", font=("arial", 13, "bold"), width=20, height=3)
        btnquite.grid(row=0, column=1, sticky='w')
        btnquite.bind("<Enter>", lambda e: self.on_enter(btnquite))
        btnquite.bind("<Leave>", lambda e: self.on_leave(btnquite))
        btnquite.bind("<Button-1>", lambda e: self.quite())  # Bind left mouse button click

 
        # Configure grid weights to allow for proper centering
        Dataframe.grid_columnconfigure(0, weight=1) 
        Dataframe.grid_columnconfigure(1, weight=1) 

        # Add space between rows by configuring row heights
        Dataframe.grid_rowconfigure(1, minsize=100) 
        Dataframe.grid_rowconfigure(5, minsize=80)
    
    
    

    
    
    # ----------------------- Single Pan Card --------------------------------------------------------------------
        
    def single_pan(self):
        image_path = fd.askopenfilename()
        if image_path:
            text = pytesseract.image_to_string(image_path)
            lines = text.split("\n")
            self.pan_no = ''
            self.name = []
            print(lines)
            for line in lines:
                
                if line.isalnum() and line[0:5].isupper() and line[5:9].isdecimal() and line[-1].isupper()  :

                       
                        self.pan_no = line
                elif re.match(r'^[A-Z\s]+$', line):
                
                    words = line.split()
                    
                    self.name = words
                    if ['INCOME','TAX','DEPARTMENT'] in self.name :
                        self.name.remove('INCOME')
                        self.name.remove('TAX')
                        self.name.remove('DEPARTMENT')
            if not self.name:
                self.pan_no, []
            elif len(self.name) == 1:
                self.pan_no, [self.name[0]]
            elif len(self.name) == 2:
                self.pan_no, [self.name[0], self.name[1]]
            elif len(self.name) == 3:
                self.pan_no, [self.name[0], self.name[1], self.name[2]]
            else:
                self.pan_no, [self.name[0], self.name[1], self.name[2]]
            print("PAN_NO : ",self.pan_no)
            self.name = " ".join(self.name)
            print("Full Name :",self.name)

        else:
            print("Error","please Choose correct Image")


        if self.pan_no=="" or self.name=="":
            messagebox.showerror("Error", "Please select a Clear image")
        else:  
            
            if not self.fetch_insertion_data(self.pan_no,self.name) :

                # Insert the new record into the database
                try:
                    conn = mysql.connector.connect(host="localhost", username="root", password="My loard is my Father", database="pan_data")
                    mycur = conn.cursor()
                    mycur.execute("INSERT INTO pan_details(pan_no, name) VALUES (%s, %s)", (self.pan_no, self.name))
                    conn.commit()
                    conn.close()

                    messagebox.showinfo("Success", "Account created successfully.")

                except mysql.connector.Error as err:
                    messagebox.showerror("Error", f"Database Error {err}")
                except Exception as e:
                    messagebox.showerror("Error", f"An error occurred: {e}")
            else:
                messagebox.showwarning("Failed","Data already exist in Database")
    #----------------------- Multiple Pan Cards -----------------------------------------------------------------------------------------------------------------
    def multiple_pan(self):
        # Open file dialog to select multiple files
        file_paths = fd.askopenfilenames(title="Select Multiple Files")

        if file_paths:
            for file_path in file_paths:
                self.perform_task(file_path)
        else:
            messagebox.showinfo("No Selection", "No files were selected.")

    def perform_task(self,file_path):
        if file_path:
            text = pytesseract.image_to_string(file_path)
            lines = text.split("\n")
            self.pan_no = ''
            self.name = []
            for line in lines:
                if line.isalnum() and line[0:5].isupper() and line[5:9].isdecimal() and line[-1].isupper():
                    self.pan_no = line
                elif re.match(r'^[A-Z\s]+$', line):
                
                    words = line.split()
                    self.name = words
                    if ['INCOME','TAX','DEPARTMENT'] in self.name :
                        self.name.remove('INCOME')
                        self.name.remove('TAX')
                        self.name.remove('DEPARTMENT')
            if not self.name:
                self.pan_no, []
            elif len(self.name) == 1:
                self.pan_no, [self.name[0]]
            elif len(self.name) == 2:
                self.pan_no, [self.name[0], self.name[1]]
            elif len(self.name) == 3:
                self.pan_no, [self.name[0], self.name[1], self.name[2]]
            else:
                self.pan_no, [self.name[0], self.name[1], self.name[2]]
            print("PAN_NO : ",self.pan_no)
            self.name = " ".join(self.name)
            print("Full Name",self.name)

        else:
            print("Error","please Choose correct Image")


        if self.pan_no=="" or self.name=="":
            messagebox.showerror("Error", "Please select a Clear image")
        else:    
            if  not self.fetch_insertion_data(self.pan_no,self.name) :

                # Insert the new record into the database
                try:
                    conn = mysql.connector.connect(host="localhost", username="root", password="My loard is my Father", database="pan_data")
                    mycur = conn.cursor()
                    mycur.execute("INSERT INTO pan_details(pan_no, name) VALUES (%s, %s)", (self.pan_no, self.name))
                    conn.commit()
                    conn.close()

                    messagebox.showinfo("Success", "Account created successfully.")

                except mysql.connector.Error as err:
                    messagebox.showerror("Failed", f"Database Error {err}")
                except Exception as e:
                    messagebox.showerror("Error", f"An error occurred: {e}")
            
            else:
                messagebox.showerror("Error", "Data already exists in the database")





   #-------------------- Fetch Data for insert in database------------------------------------------------------------------------------
    def fetch_insertion_data(self,pan_no, name):
        try:
            # Connect to the database
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="My loard is my Father",
                database="pan_data"
            )
            mycur = conn.cursor()

            # Fetch all records from the pan_details table
            mycur.execute("SELECT * FROM pan_details WHERE pan_no = %s OR name = %s", (pan_no, name))
            rows = mycur.fetchall()
            conn.close()
            return rows

        except Exception as e:
            print(f"An error occurred: {e}")
            return []  # Return an empty list if an error occurs





#---------------- Fetch All -------------------------------------------------
    # Function to fetch all data from the database
    def fetch_data(self,pan_no, name):
        try:
            # Connect to the database
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="My loard is my Father",
                database="pan_data"
            )
            mycur = conn.cursor()

            # Fetch all records from the pan_details table
            mycur.execute("SELECT * FROM pan_details")
            rows = mycur.fetchall()
            conn.close()
            return rows

        except Exception as e:
            print(f"An error occurred: {e}")
            return []  # Return an empty list if an error occurs


    def on_enter(self, button):
        button['bg'] = 'orange'  # Change background color on hover
        button['fg'] = 'black'    # Change text color on hover

    def on_leave(self, button):
        button['bg'] = 'red'      # Reset background color
        button['fg'] = 'white'     # Reset text color



    def quite(self):
        root.destroy()
        sys.exit()
#----------------------- Show Data ----------------------------------------------------------------------

    def show_data(self,pan_no,name):
        # Fetch all data from the database
        data = self.fetch_data(pan_no,name)

        if not data:
            messagebox.showinfo("No Data", "No records found in the database.")
            return

        else:

            # Create a new window to display data
            self.window1 = tk.Tk()
            self.window1.title("Pan Card Details")
            self.window1.geometry("1540x800+0+0")
            searchFrame=LabelFrame(self.window1,bd=10,relief=RIDGE,padx=50,bg="light blue",)
            searchFrame.place(x=25,y=10,width=1490,height=80)

            Detailsframe=LabelFrame(self.window1,bd=10,relief=RIDGE,padx=50,bg="light blue",
                                     font=("arial",30,"bold"),text="PAN Details",fg="red")
            Detailsframe.place(x=25,y=100,width=1490,height=500)
            Buttonframe=LabelFrame(self.window1,bd=10,relief=RIDGE,padx=50,bg="light blue",
                                     font=("arial",30,"bold"))
            Buttonframe.place(x=25,y=620,width=1490,height=80)

            btnback = Button(Buttonframe, text="Back", bg="red", fg="white", font=("arial", 12, "bold"), width=15, height=2, padx=2, pady=6)
            btnback.grid(row=0, column=1, sticky='w', padx=(0, 5))
            btnback.bind("<Enter>", lambda e: self.on_enter(btnback))
            btnback.bind("<Leave>", lambda e: self.on_leave(btnback))
            btnback.bind("<Button-1>", lambda e: self.window1.destroy())  # Bind left mouse button click

            # Add a search field and button for searching data
            self.search_field = Entry(searchFrame, font=("arial", 13, "bold") )
            self.search_field.place(x=1000,y=19)

            btnsearch = Button(searchFrame, text="Search", bg="red", fg="white", font=("arial", 13, "bold"), width=15, height=1, padx=2, pady=6)
            btnsearch.place(x=1200,y=11)
            btnsearch.bind("<Enter>", lambda e: self.on_enter(btnsearch))
            btnsearch.bind("<Leave>", lambda e: self.on_leave(btnsearch))
            btnsearch.bind("<Button-1>", lambda e: self.search_data(data))  # Bind left mouse button click

            btndelete= Button(Buttonframe, text="Delete", bg="red", fg="white", font=("arial", 12, "bold"), width=15, height=2, padx=2, pady=6)
            btndelete.grid(row=0, column=2, sticky='w', padx=(0, 5))
            btndelete.bind("<Enter>", lambda e: self.on_enter(btndelete))
            btndelete.bind("<Leave>", lambda e: self.on_leave(btndelete))
            btndelete.bind("<Button-1>", lambda e: delete_record(self))
    #---------------------------------------------------------------------------------------------------------------


            # Create a Treeview widget
            columns = ("id", "pan_no", "name")  # Example column names, modify based on your database schema

            tree = ttk.Treeview(Detailsframe, columns=columns, show='headings')

            # Define column headings dynamically based on column names
            for col in columns:
                tree.heading(col, text=col.replace('_', ' ').title())
    
            # Define column widths (optional)
            for col in columns:
                tree.column(col, width=0)

            # # Clear any previous data in the Treeview
            tree.delete(*tree.get_children())

            # Insert data into the Treeview
            for row in data:
                tree.insert("", 'end', values=row)

            # Pack the Treeview widget
            tree.pack(expand=True, fill='both')

        def delete_record(self):

            selected_row = tree.selection()
            if not selected_row:
                messagebox.showerror("Error", "Please select a record to delete.")
                return
    
            record_id = tree.item(selected_row, "values")[0]  # Assuming the first column is the ID
            confirm = messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete record {record_id}?")
            if confirm:
                try:
                    # Connect to the database
                    with mysql.connector.connect(
                        host="localhost",
                        username="root",
                        password="My loard is my Father",
                        database="pan_data"
                    ) as conn:
                        mycur = conn.cursor()
                        # Use %s for parameterized queries in MySQL
                        mycur.execute("DELETE FROM pan_details WHERE id = %s", (record_id,))
                        conn.commit()
    
                    if mycur.rowcount > 0:
                        messagebox.showinfo("Record Deleted", f"Record {record_id} deleted successfully.")
                        self.pan_no, self.name = "", ""
                        self.fetch_data(pan_no,name)  # Refresh the Treeview
                        self.window1.destroy()
                        self.show_data(pan_no,name)
                    else:
                        messagebox.showwarning("Not Found", f"No record found with ID {record_id}.")
    
                except mysql.connector.Error as err:
                    messagebox.showerror("Database Error", f"Error: {err}")
                except Exception as e:
                    messagebox.showerror("Error", f"An error occurred: {e}")

#------------------------- Search Record ----------------------------------------------
    def search_data(self,data):
        search_term = self.search_field.get().lower()

        if not search_term:
            messagebox.showwarning("Search Warning", "Please enter PAN number or Name to search.")
            return

        try:
            with mysql.connector.connect(
                host="localhost",
                username="root",
                password="My loard is my Father",
                database="pan_data"
            ) as conn:
                mycur = conn.cursor()
                mycur.execute("SELECT * FROM pan_details WHERE LOWER(pan_no) LIKE %s OR LOWER(name) LIKE %s", 
                              (f"%{search_term}%", f"%{search_term}%"))
                data = mycur.fetchall()

                if data:
                    if not data:
                        messagebox.showinfo("No Data", "No records found in the database.")
                        return
                    else:

                        # Create a new window to display data
                        self.window = tk.Tk()
                        self.window.title("Pan Card Details")
                        self.window.geometry("1540x800+0+0")
                        searchFrame=LabelFrame(self.window,bd=10,relief=RIDGE,padx=50,bg="light blue",)
                        searchFrame.place(x=25,y=10,width=1490,height=80)
                        Detailsframe=LabelFrame(self.window,bd=10,relief=RIDGE,padx=50,bg="light blue",
                                                 font=("arial",30,"bold"),text="PAN Details",fg="red")
                        Detailsframe.place(x=25,y=100,width=1490,height=500)
                        Buttonframe=LabelFrame(self.window,bd=10,relief=RIDGE,padx=50,bg="light blue",
                                                 font=("arial",30,"bold"))
                        Buttonframe.place(x=25,y=620,width=1490,height=80)

                        btnback = Button(Buttonframe, text="Back", bg="red", fg="white", font=("arial", 12, "bold"), width=15, height=2, padx=2, pady=6)
                        btnback.grid(row=0, column=1, sticky='w', padx=(0, 5))
                        btnback.bind("<Enter>", lambda e: self.on_enter(btnback))
                        btnback.bind("<Leave>", lambda e: self.on_leave(btnback))
                        btnback.bind("<Button-1>", lambda e: self.window.destroy())  # Bind left mouse button click
                        
                        btndelete = Button(Buttonframe, text="Delete", bg="red", fg="white", font=("arial", 13, "bold"), width=15, height=2, padx=2, pady=6)
                        btndelete.grid(row=0, column=2, sticky='w', padx=(0, 5))
                        btndelete.bind("<Enter>", lambda e: self.on_enter(btndelete))
                        btndelete.bind("<Leave>", lambda e: self.on_leave(btndelete))
                        btndelete.bind("<Button-1>", lambda e: delete_record(self))  # Bind left mouse button click

                        # Add a search field and button for searching data
                        self.search_field = Entry(searchFrame, font=("arial", 13, "bold") )
                        self.search_field.place(x=1000,y=19)

                        btnsearch = Button(searchFrame, text="Search", bg="red", fg="white", font=("arial", 13, "bold"), width=15, height=1, padx=2, pady=6)
                        btnsearch.place(x=1200,y=11)
                        btnsearch.bind("<Enter>", lambda e: self.on_enter(btnsearch))
                        btnsearch.bind("<Leave>", lambda e: self.on_leave(btnsearch))
                        btnsearch.bind("<Button-1>", lambda e: self.search_data())  # Bind left mouse button click


                        #---------------------------------------------------------------------------------------------------------------


                        # Create a Treeview widget
                        columns = ("id", "pan_no", "name")  # Example column names, modify based on your database schema

                        tree = ttk.Treeview(Detailsframe, columns=columns, show='headings')

                        # Define column headings dynamically based on column names
                        for col in columns:
                            tree.heading(col, text=col.replace('_', ' ').title())

                        # Define column widths (optional)
                        for col in columns:
                            tree.column(col, width=0)

                        # # Clear any previous data in the Treeview
                        tree.delete(*tree.get_children())

                        # Insert data into the Treeview
                        for row in data:
                            tree.insert("", 'end', values=row)

                        # Pack the Treeview widget
                        tree.pack(expand=True, fill='both')



                    def delete_record(self):
                    
                        selected_row = tree.selection()
                        if not selected_row:
                            messagebox.showerror("Error", "Please select a record to delete.")
                            return

                        record_id = tree.item(selected_row, "values")[0]  # Assuming the first column is the ID
                        confirm = messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete record {record_id}?")
                        if confirm:
                            try:
                                # Connect to the database
                                with mysql.connector.connect(
                                    host="localhost",
                                    username="root",
                                    password="My loard is my Father",
                                    database="pan_data"
                                ) as conn:
                                    mycur = conn.cursor()
                                    # Use %s for parameterized queries in MySQL
                                    mycur.execute("DELETE FROM pan_details WHERE id = %s", (record_id,))
                                    conn.commit()

                                if mycur.rowcount > 0:
                                    messagebox.showinfo("Record Deleted", f"Record {record_id} deleted successfully.")
                                    self.pan_no, self.name = "", ""
                                    self.fetch_data(self.pan_no,self.name)  # Refresh the Treeview
                                    self.window1.destroy()
                                    self.show_data(self.pan_no,self.name)
                                else:
                                    messagebox.showwarning("Not Found", f"No record found with ID {record_id}.")

                            except mysql.connector.Error as err:
                                messagebox.showerror("Database Error", f"Error: {err}")
                            except Exception as e:
                                messagebox.showerror("Error", f"An error occurred: {e}")


                else:
                    messagebox.showinfo("No Data", "No records found matching the search term.")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")

#------------------------------------------------------------------------

#-----------------------------------------------------------






if __name__ == '__main__':
    root = Tk()
    app = pan_card(root)

    root.mainloop()
   
