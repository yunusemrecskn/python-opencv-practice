# -*- coding: utf-8 -*-
"""
Created on Mon Sep  5 13:58:25 2022

@author: acer
"""

import cv2

from matplotlib import pyplot as plt

resim = cv2.imread("emre.jpg",0) 

cv2.namedWindow("resim",cv2.WINDOW_NORMAL)

cv2.imshow("resim",resim)

cv2.imshow("resim penceresi",resim)

plt.imshow(resim,cmap="gray")

plt.show()

k = cv2.waitKey(0)

if k == 27:
    print("ESC tuşuna bas")
    
elif k == ord("q"):
    print("q tuşuna bas, resim kaydedildi.")
    
    cv2.imwrite("emre.jpg",resim)

# cv2.destroyWindow("resim penceresi")

cv2.destroyAllWindows()