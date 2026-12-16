#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 12:10:18 2026

@author: da208250
"""

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

plt.close('all')

N = 256
Image1 = np.zeros((N,N))

for i in range(N):
    for j in range(N):
        Image1[i,j] = np.sin(2*np.pi*(i+j)/10)
        
plt.imshow(Image1)

Fimg = np.fft.fft2(Image1)
plt.figure(2)
#plt.plot(np.abs(Fimg, Image1))
plt.imshow(np.fft.fftshift(np.abs(Fimg)))

Image2 = np.zeros((N,N))
sigma = 10
for i in range(N):
    for j in range(N):
        Image2[i,j] = np.exp(-((i-128)**2 + (j-128)**2)/(2*sigma**2))

plt.figure(3)        
plt.imshow(Image2)

Fimg2 = np.fft.fft2(Image2)
plt.figure(4)
#plt.plot(np.abs(Fimg2, Image2))
plt.imshow(np.fft.fftshift(np.abs(Fimg2)))

plt.figure(5)
plt.imshow(np.fft.fftshift(np.angle(Fimg2)), cmap=mpl.colormaps['twilight'])

FsImg2 = np.fft.fftshift(np.fft.fft2(np.fft.fftshift(Image2)))
plt.figure(6)
plt.imshow(np.angle(FsImg2), cmap=mpl.colormaps['twilight'])

Image3 = np.zeros((N,N))
sigma = 10
for i in range(N):
    for j in range(N):
        Image3[i,j] = np.exp(-((i-100)**2 + (j-100)**2)/(2*sigma**2))

Imagesum = Image2 + Image3

Fimgsum = np.fft.fft2(Imagesum)
plt.figure(7)
#plt.plot(np.abs(Fimg2, Image2))
plt.imshow(np.fft.fftshift(np.abs(Fimgsum)))

FsImgsum = np.fft.fftshift(np.fft.fft2(np.fft.fftshift(Imagesum)))
plt.figure(8)
plt.imshow(np.angle(FsImgsum), cmap=mpl.colormaps['twilight'])

#Rectangular
Image4 = np.zeros((N,N))
width = 40
height = 40
for i in range(N):
    for j in range(N):
        if (abs(i-128) <= height/2 and abs(j-128) <= width/2):
            Image4[i,j] = 1
plt.figure(9)
plt.imshow(Image4, cmap='gray')
plt.title("Rectangle centered at (129,129)")

Fimg4 = np.fft.fft2(Image4)

plt.figure(10)
plt.imshow(np.fft.fftshift(np.abs(Fimg4)))
plt.title("Amplitude spectrum")
plt.figure(11)
plt.imshow(np.fft.fftshift(np.angle(Fimg4)),
           cmap=mpl.colormaps['twilight'])
plt.title("Phase spectrum")

Image5 = np.zeros((N,N))

width = 40
height = 40

for i in range(N):
    for j in range(N):
        if (abs(i-100) <= height/2 and abs(j-100) <= width/2):
            Image5[i,j] = 1
            Image5[i+5,j+5] = 1

plt.figure(12)
plt.imshow(Image5, cmap='gray')
plt.title("Rectangle centered at (100,100)")

Fimg5 = np.fft.fft2(Image5)
plt.figure(13)
plt.imshow(np.fft.fftshift(np.abs(Fimg5)))
plt.title("Amplitude spectrum")
plt.figure(14)
plt.imshow(np.fft.fftshift(np.angle(Fimg5)),
           cmap=mpl.colormaps['twilight'])
plt.title("Phase spectrum")

Image4 = np.zeros((N,N))

R = 20  # Radius in pixels

for i in range(N):
    for j in range(N):
        if (i-128)**2 + (j-128)**2 <= R**2:
            Image4[i,j] = 1

plt.figure(15)
plt.imshow(Image4, cmap='gray')
plt.title("Disk centered at (129,129)")

Fimg4 = np.fft.fft2(Image4)

plt.figure(16)
plt.imshow(np.fft.fftshift(np.abs(Fimg4)))
plt.title("Amplitude spectrum")
plt.figure(17)
plt.imshow(np.fft.fftshift(np.angle(Fimg4)),
           cmap=mpl.colormaps['twilight'])
plt.title("Phase spectrum")

Image6 = np.zeros((N,N))
R = 20

for i in range(N):
    for j in range(N):
        if (i-128)**2 + (j-128)**2 <= R**2:
            Image6[i,j] = 1

plt.figure(18)
plt.imshow(Image6)

Fimg6 = np.fft.fft2(Image6)

plt.figure(19)
plt.imshow(np.fft.fftshift(np.abs(Fimg6)))

FsImg6 = np.fft.fftshift(np.fft.fft2(np.fft.fftshift(Image6)))

plt.figure(20)
plt.imshow(np.angle(FsImg6), cmap=mpl.colormaps['twilight'])
