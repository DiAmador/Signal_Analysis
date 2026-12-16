# -*- coding: utf-8 -*-
"""
Éditeur de Spyder

Ceci est un script temporaire.
"""
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import soundfile as sf

plt.close('all')

# violin, fsv = sf.read('ViolinLaPeriod.wav')
# Nv = len(violin)
# timev = np.arange(Nv)/fsv


# flute, fsf= sf.read('FluteLaPeriod.wav')
# Nf = len(flute)
# timef = np.arange(Nf)/fsf

# trumpet, fst= sf.read('TrumpetLaPeriod.wav')
# Nt = len(trumpet)
# timet = np.arange(Nt)/fst

# piano, fsp= sf.read('PianoLaPeriod.wav')
# Np = len(piano)
# timep = np.arange(Np)/fsp

# fig0, axs0 = plt.subplots(2,2)
# axs0[0,0].plot(timep*1000, piano)
# axs0[1,0].plot(timev*1000, violin)
# axs0[0,1].plot(timef*1000, flute)
# axs0[1,1].plot(timet*1000, trumpet)
# plt.tight_layout()
# plt.show()

#pianolong = piano
# #for i in np.arange(1000):
# #    pianolong = np.concatenate((pianolong, piano))

# #pianolong=np.array(list(piano)*1000)

# Ftviolin = np.fft.fft(violin)
# Ftflute = np.fft.fft(flute)
# Ftpiano = np.fft.fft(piano)
# Fttrumpet = np.fft.fft(trumfig1, axs1 = plt.subplots(2,2)
# axs1[0,0].stem(freqp, np.abs(Ftpiano))
# axs1[1,0].stem(freqv, np.abs(Ftviolin))
# axs1[0,1].stem(freqf, np.abs(Ftflute))
# axs1[1,1].stem(freqt, np.abs(Fttrumpet))
# plt.tight_layout()
# plt.show()

# fig2, axs2 = plt.subplots(2,2)
# axs2[0,0].set_xlim(0, 10000)
# axs2[0,0].stem(freqp, np.abs(Ftpiano))
# axs2[0,1].set_xlim(0, 10000)
# axs2[0,1].stem(freqf, np.abs(Ftflute))
# axs2[1,0].set_xlim(0, 10000)
# axs2[1,0].stem(freqv, np.abs(Ftviolin))
# axs2[1,1].set_xlim(0, 10000)
# axs2[1,1].stem(freqt, np.abs(Fttrumpet))
# plt.tight_layout()

# freqp = np.arange(Np)*(fsp/Np)
# freqv = np.arange(Nv)*(fsv/Nv)
# freqf = np.arange(Nf)*(fsf/Nf)
# freqt = np.arange(Nt)*(fst/Nt)

# fig1, axs1 = plt.subplots(2,2)
# axs1[0,0].stem(freqp, np.abs(Ftpiano))
# axs1[1,0].stem(freqv, np.abs(Ftviolin))
# axs1[0,1].stem(freqf, np.abs(Ftflute))
# axs1[1,1].stem(freqt, np.abs(Fttrumpet))
# plt.tight_layout()
# plt.show()

# fig2, axs2 = plt.subplots(2,2)
# axs2[0,0].set_xlim(0, 10000)
# axs2[0,0].stem(freqp, np.abs(Ftpiano))
# axs2[0,1].set_xlim(0, 10000)
# axs2[0,1].stem(freqf, np.abs(Ftflute))
# axs2[1,0].set_xlim(0, 10000)
# axs2[1,0].stem(freqv, np.abs(Ftviolin))
# axs2[1,1].set_xlim(0, 10000)
# axs2[1,1].stem(freqt, np.abs(Fttrumpet))
# plt.tight_layout()
# plt.show()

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
pP, fspP= sf.read('PianoLa.wav')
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