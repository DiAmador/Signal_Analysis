#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 11:17:04 2026

@author: da208250
"""

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import soundfile as sf

plt.close('all')


vP, fsvP = sf.read('ViolinLa.wav')
vP = vP[:,0]
NvP = len(vP)
timevP = np.arange(NvP)/fsvP
fP, fsfP= sf.read('FluteLa.wav')
fP = fP[:,0]
NfP = len(fP)
timefP = np.arange(NfP)/fsfP
tP, fstP= sf.read('TrumpetLa.wav')
tP = tP[:,0]
NtP = len(tP)
timetP = np.arange(NtP)/fstP
pP, fspP= sf.read('Piano.ogg')
pP = pP[:,0]
NpP = len(pP)
timepP = np.arange(NpP)/fspP

fig3, axs3 = plt.subplots(2,2)
axs3[0,0].plot(timepP*1000, pP)
axs3[1,0].plot(timevP*1000, vP)
axs3[0,1].plot(timefP*1000, fP)
axs3[1,1].plot(timetP*1000, tP)
plt.tight_layout()
plt.show()

FtvP = np.fft.fft(vP)
FtfP = np.fft.fft(fP)
FtpP = np.fft.fft(pP)
FttP = np.fft.fft(tP)

freqpP = np.arange(NpP)*(fspP/NpP)
freqvP = np.arange(NvP)*(fsvP/NvP)
freqfP = np.arange(NfP)*(fsfP/NfP)
freqtP = np.arange(NtP)*(fstP/NtP)

fig4, axs4 = plt.subplots(2,2)
axs4[0,0].plot(freqpP, np.abs(FtpP))
axs4[1,0].plot(freqvP, np.abs(FtvP))
axs4[0,1].plot(freqfP, np.abs(FtfP))
axs4[1,1].plot(freqtP, np.abs(FttP))
plt.tight_layout()
plt.show()

fig5, axs5 = plt.subplots(2,2)
axs5[0,0].set_xlim(0, 10000)
axs5[0,0].plot(freqpP, np.abs(FtpP))
axs5[0,1].set_xlim(0, 10000)
axs5[0,1].plot(freqfP, np.abs(FtfP))
axs5[1,0].set_xlim(0, 10000)
axs5[1,0].plot(freqvP, np.abs(FtvP))
axs5[1,1].set_xlim(0, 10000)
axs5[1,1].plot(freqtP, np.abs(FttP))
plt.tight_layout()
plt.show()

lN_v = 0.1*fsvP
N_v = np.log2(lN_v)
lN_f = 0.1*fsfP
N_f = np.log2(lN_f)
lN_p = 0.1*fspP
N_p = np.log2(lN_p)
lN_t = 0.1*fstP
N_t = np.log2(lN_t)

Nwv = int(2**np.ceil(N_v))
Nwf = int(2**np.ceil(N_f))
Nwp = int(2**np.ceil(N_p))
Nwt = int(2**np.ceil(N_t))

s = 4
Nsv = int(np.floor((NvP-Nwv)/(Nwv/s)))
Nsf = int(np.floor((NfP-Nwf)/(Nwf/s)))
Nsp = int(np.floor((NpP-Nwp)/(Nwp/s)))
Nst = int(np.floor((NtP-Nwt)/(Nwt/s)))

vspectr = np.zeros((Nwv,Nsv), dtype = np.dtype('complex'))
fspectr = np.zeros((Nwf,Nsf), dtype = np.dtype('complex'))
pspectr = np.zeros((Nwp,Nsp), dtype = np.dtype('complex'))
tspectr = np.zeros((Nwt,Nst), dtype = np.dtype('complex'))

for i in range(Nsv):
    start = int(i*Nwv/s)
    stop = int(start + Nwv)
    vspectr[:,i] = np.fft.fft(vP[start:stop])
    
for i in range(Nsf):
    start = int(i*Nwf/s)
    stop = int(start + Nwf)
    fspectr[:,i] = np.fft.fft(fP[start:stop])

for i in range(Nsp):
    start = int(i*Nwp/s)
    stop = int(start + Nwp)
    pspectr[:,i] = np.fft.fft(pP[start:stop])

for i in range(Nst):
    start = int(i*Nwt/s)
    stop = int(start + Nwt)
    tspectr[:,i] = np.fft.fft(tP[start:stop])    

fig6, axs6 = plt.subplots(2,2)
axs6[0,0].pcolormesh(np.log(np.abs(pspectr)))
axs6[0,1].pcolormesh(np.log(np.abs(fspectr)))
axs6[1,0].pcolormesh(np.log(np.abs(vspectr)))
axs6[1,1].pcolormesh(np.log(np.abs(tspectr)))
plt.tight_layout()
plt.show()

timesv = np.arange(Nsv)*(Nwv/s)*(1/fsvP)
timesf = np.arange(Nsf)*(Nwf/s)*(1/fsfP)
timesp = np.arange(Nsp)*(Nwp/s)*(1/fspP)
timest = np.arange(Nst)*(Nwt/s)*(1/fstP)

freqsv = np.arange(Nwv)*(fsvP/Nwv)
freqsf = np.arange(Nwf)*(fsfP/Nwf)
freqsp = np.arange(Nwp)*(fspP/Nwp)
freqst = np.arange(Nwt)*(fstP/Nwt)

fig7, axs7 = plt.subplots(2,2)
axs7[0,0].pcolormesh(timesp,freqsp,np.log(np.abs(pspectr)))
axs7[0,1].pcolormesh(timesf,freqsf,np.log(np.abs(fspectr)))
axs7[1,0].pcolormesh(timesv,freqsv,np.log(np.abs(vspectr)))
axs7[1,1].pcolormesh(timest,freqst,np.log(np.abs(tspectr)))
plt.tight_layout()
plt.show()

#Hamming
for i in range(Nsv):
    start = int(i*Nwv/s)
    stop = int(start + Nwv)
    vspectr[:,i] = np.fft.fft(vP[start:stop]*np.hanning(Nwv))
    
for i in range(Nsf):
    start = int(i*Nwf/s)
    stop = int(start + Nwf)
    fspectr[:,i] = np.fft.fft(fP[start:stop]*np.hanning(Nwf))

for i in range(Nsp):
    start = int(i*Nwp/s)
    stop = int(start + Nwp)
    pspectr[:,i] = np.fft.fft(pP[start:stop]*np.hanning(Nwp))

for i in range(Nst):
    start = int(i*Nwt/s)
    stop = int(start + Nwt)
    tspectr[:,i] = np.fft.fft(tP[start:stop]*np.hanning(Nwt))    

fig8, axs8 = plt.subplots(2,2)
axs8[0,0].pcolormesh(timesp,freqsp,np.log(np.abs(pspectr)))
axs8[0,1].pcolormesh(timesf,freqsf,np.log(np.abs(fspectr)))
axs8[1,0].pcolormesh(timesv,freqsv,np.log(np.abs(vspectr)))
axs8[1,1].pcolormesh(timest,freqst,np.log(np.abs(tspectr)))
plt.tight_layout()
plt.show()

fig9, axs9 = plt.subplots(2,2)
axs9[0,0].set_ylim(0,4000)
axs9[0,0].pcolormesh(timesp,freqsp,np.log(np.abs(pspectr)))
axs9[0,1].set_ylim(5*442-50, 5*442+50)
axs9[0,1].pcolormesh(timesf,freqsf,np.log(np.abs(fspectr)))
axs9[1,0].set_ylim(5*442-50, 5*442+50)
axs9[1,0].pcolormesh(timesv,freqsv,np.log(np.abs(vspectr)))
axs9[1,1].set_ylim(5*442-50, 5*442+50)
axs9[1,1].pcolormesh(timest,freqst,np.log(np.abs(tspectr)))
plt.tight_layout()
plt.show()

r = 2**(1/12)
fo = 442
notes = ['La','La#','Si','Do','Do#','Re','Mi','Mi#','Fa','Fa#','Sol','Sol#']
plt.figure()
plt.pcolormesh(timesp, freqsp, np.log(np.abs(pspectr)),
               shading='auto')
for n in range(12):
    plt.plot([0, np.max(timesp)],
             [fo*r**n, fo*r**n], 'w--')
    plt.text(0, fo*r**n, notes[n], color='white')
plt.ylim(400, 900)
plt.tight_layout()
plt.show()
