import numpy as np
from numpy import sqrt
import sympy
import matplotlib.pyplot as plt
import time

# Кинематические параметры
r = .03
beta_2 = np.deg2rad(36)
alpha_1 = np.deg2rad(80)
alpha_2 = np.deg2rad(79)

# Ввод нужных углов
Ox = float(input(''))
Oy = float(input(''))
Oz = float(input('')) + 0.55 
t_0 = time.time()

sin_Ox = np.sin(Ox)
sin_Oy = np.sin(Oy)
sin_Oz = np.sin(Oz)
cos_Ox = np.cos(Ox)
cos_Oy = np.cos(Oy)
cos_Oz = np.cos(Oz)

T_0 = [(-4.97953880236927e+28*cos_Ox*sin_Oy*sin_Oz + 3.61784670977416e+28*cos_Oy*sin_Oz\
        + 4.97953880236927e+28*cos_Oz*sin_Ox + 6.0025341435671e+28*sqrt(-0.0213966856221897*cos_Ox**2*cos_Oy**2\
        + 0.688190960235584*cos_Ox**2*cos_Oz**2*sin_Oy**2 + 0.688190960235586*cos_Ox**2*sin_Oy**2*sin_Oz**2\
        - 0.999999999999996*cos_Ox*cos_Oy*cos_Oz**2*sin_Oy - cos_Ox*cos_Oy*sin_Oy*sin_Oz**2 - 0.0310912041257634*cos_Ox*cos_Oy*sin_Oy\
        - 0.0581229263318861*cos_Ox*cos_Oy - 5.59045932065934e-15*cos_Ox*cos_Oz*sin_Ox*sin_Oy*sin_Oz\
        + 0.363271264002679*cos_Oy**2*cos_Oz**2 + 0.363271264002681*cos_Oy**2*sin_Oz**2 + 4.06170644754297e-15*cos_Oy*cos_Oz*sin_Ox*sin_Oz\
        + 0.688190960235586*cos_Oz**2*sin_Ox**2 + 0.688190960235584*sin_Ox**2*sin_Oz**2 - 0.0112945410221314*sin_Oy**2\
        - 0.0422287778322379*sin_Oy - 0.0394719376756929))/(8.78027042342419e+27*cos_Ox*cos_Oy - 4.97953880236926e+28*cos_Ox*cos_Oz*sin_Oy\
        + 3.61784670977415e+28*cos_Oy*cos_Oz - 4.97953880236926e+28*sin_Ox*sin_Oz + 6.37923987000531e+27*sin_Oy + 1.19255622110341e+28),
        (-4.97953880236927e+28*cos_Ox*sin_Oy*sin_Oz + 3.61784670977416e+28*cos_Oy*sin_Oz + 4.97953880236927e+28*cos_Oz*sin_Ox\
        - 6.0025341435671e+28*sqrt(-0.0213966856221897*cos_Ox**2*cos_Oy**2 + 0.688190960235584*cos_Ox**2*cos_Oz**2*sin_Oy**2\
        + 0.688190960235586*cos_Ox**2*sin_Oy**2*sin_Oz**2 - 0.999999999999996*cos_Ox*cos_Oy*cos_Oz**2*sin_Oy\
        - cos_Ox*cos_Oy*sin_Oy*sin_Oz**2 - 0.0310912041257634*cos_Ox*cos_Oy*sin_Oy - 0.0581229263318861*cos_Ox*cos_Oy\
        - 5.59045932065934e-15*cos_Ox*cos_Oz*sin_Ox*sin_Oy*sin_Oz + 0.363271264002679*cos_Oy**2*cos_Oz**2\
        + 0.363271264002681*cos_Oy**2*sin_Oz**2 + 4.06170644754297e-15*cos_Oy*cos_Oz*sin_Ox*sin_Oz + 0.688190960235586*cos_Oz**2*sin_Ox**2\
        + 0.688190960235584*sin_Ox**2*sin_Oz**2 - 0.0112945410221314*sin_Oy**2 - 0.0422287778322379*sin_Oy - 0.0394719376756929))\
        /(8.78027042342419e+27*cos_Ox*cos_Oy - 4.97953880236926e+28*cos_Ox*cos_Oz*sin_Oy + 3.61784670977415e+28*cos_Oy*cos_Oz\
        - 4.97953880236926e+28*sin_Ox*sin_Oz + 6.37923987000531e+27*sin_Oy + 1.19255622110341e+28)]

T_1 = []

T_2 = []
print(time.time() - t_0)
print(T_0)
