#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 10:56:18 2026

@author: da208250
"""

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

plt.close('all')

image = mpimg.imread('LymphocyteGray.jpg')
plt.imshow(image)

Fimg = np.fft.fft2(image)
plt.figure(2)
#plt.plot(np.abs(Fimg, Image1))
plt.imshow(np.fft.fftshift(np.log10(np.abs(Fimg))))

FsImg = np.fft.fftshift(np.fft.fft2(np.fft.fftshift(image)))
plt.figure(3)
plt.imshow(np.angle(FsImg))

InvFsImg = np.fft.fftshift(np.fft.ifft2(np.fft.fftshift(FsImg)))
plt.figure(4)
plt.imshow(np.abs(InvFsImg))
plt.figure(5)
plt.imshow(np.angle(InvFsImg))

N = 256
R = 20

flp = np.zeros((N, N))

for i in range(N):
    for j in range(N):
        if (i-N/2)**2 + (j-N/2)**2 <= R**2:
            flp[i,j] = 1

plt.figure(6)
plt.imshow(flp)

plt.figure(7)
plt.imshow(np.log10(np.abs(FsImg * flp)))

Fflp = FsImg * flp

plt.figure(8)
plt.imshow(np.abs(np.fft.fftshift(np.fft.ifft2(np.fft.fftshift(Fflp)))))

fhp = np.zeros((N, N))

for i in range(N):
    for j in range(N):
        if (i-N/2)**2 + (j-N/2)**2 <= R**2:
            fhp[i,j] = 0
        else:
            fhp[i,j] = 1

plt.figure()
plt.imshow(fhp)

plt.figure()
plt.imshow(np.log10(np.abs(FsImg * fhp)))

Ffhp = FsImg * fhp

plt.figure()
plt.imshow(np.abs(np.fft.fftshift(np.fft.ifft2(np.fft.fftshift(Ffhp)))))

glp = np.zeros((N, N))

for i in range(N):
    for j in range(N):
        glp[i,j] = np.exp(-((i-128)**2 + (j-128)**2) / 20**2)
        
plt.figure()
plt.imshow(glp)

plt.figure()
plt.imshow(np.log10(np.abs(FsImg * glp)))

Fglp = FsImg * glp

plt.figure()
plt.imshow(np.abs(np.fft.fftshift(np.fft.ifft2(np.fft.fftshift(Fglp)))))

orders = [1, 2, 5]
D0 = 20

for n in orders:
    Butterworth = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            D2 = (i-128)**2 + (j-128)**2
            Butterworth[i,j] = 1 / (1 + (D2 / D0**2)**n)

plt.figure()
plt.imshow(Butterworth)

plt.figure()
plt.imshow(np.log10(np.abs(FsImg * Butterworth)))

FBu = FsImg * Butterworth

plt.figure()
plt.imshow(np.abs(np.fft.fftshift(np.fft.ifft2(np.fft.fftshift(FBu)))))
