"""
Mooney App 

created by Laurawang 
"""
#import required libraries
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
#import my mooney transformation functions 
from MooneyTransformFunctions import *
from tkinter import filedialog
import cv2 


class View(tk.Frame):
    """Draw and redraw images
    """
    SIZE = 600
    def __init__(self, parent):
        super().__init__(parent, bg = 'light blue', width = self.SIZE,
                         height= self.SIZE)
        
        self._instance = None
        self._instance_label = None

    def draw(self, fileimage:str):
        image = Image.open(fileimage)#loads an image 
        #resize 
        im_resized = image.resize((self.SIZE, self.SIZE))
        self._instance = ImageTk.PhotoImage(im_resized)#creates a data instance 
        self._instance_label = ttk.Label(self, image = self._instance, compound='top')
        self._instance_label.pack()
    
    def redraw(self, array):
        #creates a new instance 
        img = Image.fromarray(array)
        img = img.resize((self.SIZE, self.SIZE))
        self._instance = ImageTk.PhotoImage(img)
        self._instance_label.config(image = self._instance)
        self._instance_label.pack()
        
    def clear(self):
        for widgets in self.winfo_children():
            widgets.destroy()

class Controls(tk.Frame):
    BUTTON_WIDTH = 10
    def __init__(self, parent, screen):
        super().__init__(parent)
        
        #buttons
        BlurBtn = tk.Button(self, text="Blur", width=self.BUTTON_WIDTH,
                            command= self.blurr)
        BlurBtn.pack(side=tk.LEFT)
        
        MooneyBtn = tk.Button(self, text="Mooney", width=self.BUTTON_WIDTH,
                            command= self.mooney)
        MooneyBtn.pack(side=tk.LEFT)
        
        MooneyBtn = tk.Button(self, text="Undo", width=self.BUTTON_WIDTH,
                            command= self.undo)
        MooneyBtn.pack(side=tk.LEFT)
        
        
        self._mode = None
        
    def blurr(self):
            self._mode = 'blurr'
        
    def mooney(self):
            self._mode = 'mooney'
    
    def undo(self):
            self._mode = 'undo'
        
            
    def get_state(self):
        return self._mode
    

#AppControl
class MooneyApp(object):
    """ Basic App window design"""

    def __init__(self, master):
        """Initialise the app window with a four buttons and a screen.
        """
        self._master = master
        self._master.title("Mooney App")
        self._view = View(master)
        self._controls = Controls(master, self._view)
        self._controls.pack(side=tk.TOP)
        self._view.pack(side=tk.BOTTOM, expand=1, fill=tk.BOTH)
        
        # create menu bar
        menubar = tk.Menu(master)
        master.config(menu=menubar) # tell master what its menubar is

        # within the menu bar create the file menu
        filemenu = tk.Menu(menubar)
        menubar.add_cascade(label="File", menu=filemenu) # tell menubar what its menu is 

        # within the file menu create the file processing options
        filemenu.add_command(label="Open", command=self.open_file)
        filemenu.add_command(label="Save", command=self.save_file)
        filemenu.add_command(label='Discard', command=self.ditch_file)
        
        #current states of the imported image 
        self._filename = None
        self._mooney = None
        
        master.bind('<Button-1>', self.evaluate_button_press)
    
    
    def open_file(self):
        filename = filedialog.askopenfilename()
        if filename:
            self._filename = filename
            self._master.title(self._filename)
            #create an instance of the image array 
            self._mooney = Mooneyimg(self._filename)
            #draws the original image 
            self._view.draw(self._filename)
            
    def save_file(self):
        filename = filedialog.asksaveasfilename()
        #self._master.title(filename)
        #save img
        print(f"this is {filename} path")
        img = self._mooney.get_img_array()
        cv2.imwrite(filename+'.jpg',img)
        #reset 
        self.ditch_file()
    
    def ditch_file(self):
        #clear the frame 
        self._view.clear()
        #clear the filepath
        self._filename = None
        self._mooney = None
        
            
    def evaluate_button_press(self,event:tk.Event):
        """
        Evaluates button presss and make the changes, then redraw

        """
        mode = self._controls.get_state()
        if self._mooney != None:
            self._mooney.evaluate_button_press(mode)
            array = self._mooney.get_img_array()
            self._view.redraw(array)
            

root = tk.Tk()
app = MooneyApp(root)
root.mainloop()



