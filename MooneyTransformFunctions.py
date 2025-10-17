
"""
Mooney Functions only

@author: LauraWang
"""

import cv2
import numpy as np
#import glob
#import os
from tkinter import ttk
from PIL import Image, ImageTk



class Mooneyimg():
    """An instance of Mooney image"""
    def __init__(self, filename):
        imgdata = Image.open(filename)
        self._filename = filename 
        self._imgarray = np.asarray(imgdata)
        self._copy = self._imgarray
        self._mooneybase = None 
    
        #initial values 
        self._level = 1
        self._median = 1.1
        
        #grayscale check 
        self._gray = False 
        
        self._originaldict = {}
             
    def get_img_array(self):
        """ Returns the current image array 
        """
        return self._imgarray
        
    def get_img_file(self):
        return self._file
    
    def get_img(self):
        """
        returns an image instance ready to be presented 
        """
        return self._python_image
        
    #Turn grayscale function
    def rgb2gray(self):
        """Return an image array into grayscale
        """
        if self._gray == False:
            r, g, b = self._imgarray[:,:,0], self._imgarray[:,:,1], self._imgarray[:,:,2]
            self._imgarray = 0.2989 * r + 0.5870 * g + 0.1140 * b
            self._imgarray = self._imgarray/255
            self._gray = True


    #Gaussian blurring function 
    def blurr(self): 
        """Return an image with given level of blurring effect
        
        Precondition: level is an odd number
        """
        if self._level < 10:
            self._imgarray = cv2.GaussianBlur(self._imgarray,(self._level,self._level),0)
            self._level += 2
        elif self._level > 10:
            self._level = 1
            output = cv2.GaussianBlur(self._imgarray,(self._level,self._level),0)
            self._imgarray += 2
       

    def mooney(self): 
        """transform image into mooney image
        """
        if 'original' not in self._originaldict:
            self.rgb2gray()
            self._originaldict['original'] = self._imgarray
            med = np.median(self._imgarray) #find median
            self._imgarray = np.where(self._imgarray < med, 0, 255)
            self._median += 0.1
        else:
            array = self._originaldict['original']
            med = np.median(array**self._median) #find median
            self._imgarray = np.where(array < med, 0, 255)
            self._median += 0.1
            
      
    
    def undo(self):
        self._imgarray = self._copy
        self._gray = False
        self._level = 1
        self._median = 1.1 
        self._originaldict = {}
    
    def evaluate_button_press(self, move):
        """
        Evaluates button presss and make the changes

        """
        if move == 'blurr':
            self.blurr()
        elif move =='mooney':
            self.mooney()
            height, width= self._imgarray.shape
            self._imgarray = self._imgarray.reshape((width, height)).astype('uint8')
        elif move == 'undo':
            self.undo()
        
        
