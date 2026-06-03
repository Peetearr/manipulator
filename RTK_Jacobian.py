import numpy as np
import sympy
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import time

# Кинематические параметры
r = .03
beta_2 = np.deg2rad(36)
alpha_1 = np.deg2rad(80)
alpha_2 = np.deg2rad(79)
t_prev = [0.0, 0.0, 0.0]
t_prev = [0.0, 0.0, 0.0]

# Ввод нужных углов
sin_Ox = sympy.symbols('sin_Ox')
sin_Oy = sympy.symbols('sin_Oy')
sin_Oz = sympy.symbols('sin_Oz')
cos_Ox = sympy.symbols('cos_Ox')
cos_Oy = sympy.symbols('cos_Oy')
cos_Oz = sympy.symbols('cos_Oz')
t_0 = time.time()

# Матрица поворота
R_x = np.array([[1.0,           0.0,            0.0],
                [0.0,           cos_Ox,         -sin_Ox],
                [0.0,           sin_Ox,         cos_Ox]])

R_y = np.array([[cos_Oy,        0.0,            sin_Oy],
                [0.0,           1.0,            0.0],
                [-sin_Oy,       0.0,            cos_Oy]])

R_z = np.array([[cos_Oz,        -sin_Oz,        0.0],
                [sin_Oz,        cos_Oz,         0.0],
                [0.0,           0.0,            1.0]])

# Векторы в системе координат энд-эффектора (x, y, z)
T_0 = sympy.symbols('T_0')
T_1 = sympy.symbols('T_1')
T_2 = sympy.symbols('T_2')

v = np.array([[-np.sin(beta_2), 0.0, np.cos(beta_2)],
    [np.sin(np.pi/6)*np.sin(beta_2), np.cos(np.pi/6)*np.sin(beta_2), np.cos(beta_2)],
    [np.sin(np.pi/6)*np.sin(beta_2), -np.cos(np.pi/6)*np.sin(beta_2), np.cos(beta_2)]])


# В базовой системе координат
v = [R_x@R_y@R_z@v[0:1].T,
    R_x@R_y@R_z@v[1:2].T,
    R_x@R_y@R_z@v[2:3].T]

w = np.array([[- (1-T_0**2)/(1+T_0**2)*np.sin(alpha_1), -2*T_0/(1 + T_0**2)*np.sin(alpha_1), -np.cos(alpha_1)], 
    [(np.sin(np.pi/6)*(1-T_1**2)/(1+T_1**2) - np.cos(np.pi/6)*2*T_1/(1 + T_1**2))*np.sin(alpha_1), (np.cos(np.pi/6)*(1-T_1**2)/(1+T_1**2) + np.sin(np.pi/6)*2*T_1/(1 + T_1**2))*np.sin(alpha_1), -np.cos(alpha_1)], 
    [(np.sin(np.pi/6)*(1-T_2**2)/(1+T_2**2) + np.cos(np.pi/6)*2*T_2/(1 + T_2**2))*np.sin(alpha_1), - (np.cos(np.pi/6)*(1-T_2**2)/(1+T_2**2) - np.sin(np.pi/6)*2*T_2/(1 + T_2**2))*np.sin(alpha_1), -np.cos(alpha_1)]])

exsist = True
t_list = []
t_list.append(sympy.simplify(sympy.solve(v[0].reshape(-1)@w[0] - np.cos(alpha_2), T_0)[1]))
t_list.append(sympy.simplify(sympy.solve(v[0].reshape(-1)@w[0] - np.cos(alpha_2), T_0)[0]))
print('33%')
t_list.append(sympy.simplify(sympy.solve(v[1].reshape(-1)@w[1] - np.cos(alpha_2), T_1)[1]))
t_list.append(sympy.simplify(sympy.solve(v[1].reshape(-1)@w[1] - np.cos(alpha_2), T_1)[0]))
print('67%')
t_list.append(sympy.simplify(sympy.solve(v[2].reshape(-1)@w[2] - np.cos(alpha_2), T_2)[1]))
t_list.append(sympy.simplify(sympy.solve(v[2].reshape(-1)@w[2] - np.cos(alpha_2), T_2)[0]))
print('100%')

t_funcs = []
for t in t_list:
    t_funcs.append(sympy.lambdify((sin_Ox, cos_Ox, sin_Oy, cos_Oy, sin_Oz, cos_Oz), t, 'numpy'))

while True:
    startTime = time.time()
    Ox = float(input('Ox (rad): '))
    Oy = float(input('Oy (rad): '))
    Oz = float(input('Oz (rad): ')) - np.deg2rad(55)

    # Создаем словарь подстановок для упрощения кода
    subs_dict = {
        'sin_Ox': np.sin(Ox), 'cos_Ox': np.cos(Ox),
        'sin_Oy': np.sin(Oy), 'cos_Oy': np.cos(Oy),
        'sin_Oz': np.sin(Oz), 'cos_Oz': np.cos(Oz)
    }

    t_current = []
    qs = []
    for i in range(3):
        t0_val = t_funcs[i*2](np.sin(Ox), np.cos(Ox), np.sin(Oy), np.cos(Oy), np.sin(Oz), np.cos(Oz))
        if t0_val == None or np.isnan(t0_val):
            t0_val = -100
        t1_val = t_funcs[i*2 + 1](np.sin(Ox), np.cos(Ox), np.sin(Oy), np.cos(Oy), np.sin(Oz), np.cos(Oz))
        if t1_val == None or np.isnan(t1_val):
            t1_val = -100
        if t1_val!=-100 and t0_val!=-100 or 1:
            t_current.append(min(t0_val, t1_val, key=abs))
        else:
            t_current.append(min(t0_val, t1_val, key=abs))
        print(f't_0={t0_val}\nt_1={t1_val}')
        qs.append(2*np.arctan(t_current[i]))
    
    print(f"qs: {qs}")

    # Координаты красных точек (v-точки)
    red_points = []
    for i in range(3):
        x_red = float(v[i][0][0].subs(subs_dict))
        y_red = float(v[i][1][0].subs(subs_dict))
        z_red = float(v[i][2][0].subs(subs_dict))
        red_points.append([x_red, y_red, z_red])

    # Координаты синих точек (w-точки)
    blue_points = []
    for i in range(3):
        x_blue = float(w[i, 0].subs(T_0 if i == 0 else T_1 if i == 1 else T_2, t_current[i]))
        y_blue = float(w[i, 1].subs(T_0 if i == 0 else T_1 if i == 1 else T_2, t_current[i]))
        z_blue = float(w[i, 2])
        blue_points.append([x_blue, y_blue, z_blue])

    # Центр
    green_point = [0.0, 0.0, 0.0]

    # Собираем все координаты для scatter
    all_x = [p[0] for p in red_points] + [green_point[0]] + [p[0] for p in blue_points]
    all_y = [p[1] for p in red_points] + [green_point[1]] + [p[1] for p in blue_points]
    all_z = [p[2] for p in red_points] + [green_point[2]] + [p[2] for p in blue_points]
    colors = ['r', 'r', 'r', 'g', 'b', 'b', 'b']

    # Создаем фигуру
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # Рисуем точки
    ax.scatter(all_x, all_y, all_z, c=colors, s=50)

    # Рисуем линии между соответствующими красными и синими точками
    for i in range(3):
        line_x = [red_points[i][0], blue_points[i][0]]
        line_y = [red_points[i][1], blue_points[i][1]]
        line_z = [red_points[i][2], blue_points[i][2]]
        ax.plot(line_x, line_y, line_z, color='purple', linewidth=2, linestyle='--')
        
        # Добавляем текст с номером звена
        ax.text((red_points[i][0] + blue_points[i][0])/2,
                (red_points[i][1] + blue_points[i][1])/2,
                (red_points[i][2] + blue_points[i][2])/2,
                f'Link {i+1}', fontsize=9, color='darkorange')

    # Рисуем линии от зеленой точки к красным (связь с основанием)
    for i in range(3):
        j = i+1
        if i == 2:
            j = 0
        line_x = [red_points[i][0], red_points[j][0]]
        line_y = [red_points[i][1], red_points[j][1]]
        line_z = [red_points[i][2], red_points[j][2]]
        ax.plot(line_x, line_y, line_z, color='gray', linewidth=1, alpha=0.5)

    # Настройки графика
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title(f'Параллельный сферический манипулятор\nOx={np.rad2deg(Ox):.1f}°, Oy={np.rad2deg(Oy):.1f}°, Oz={np.rad2deg(Oz+np.deg2rad(55)):.1f}°')
    
    # Устанавливаем одинаковый масштаб для всех осей
    max_range = max(max(all_x) - min(all_x), max(all_y) - min(all_y), max(all_z) - min(all_z)) / 2
    mid_x = (max(all_x) + min(all_x)) / 2
    mid_y = (max(all_y) + min(all_y)) / 2
    mid_z = (max(all_z) + min(all_z)) / 2
    ax.set_xlim(mid_x - max_range, mid_x + max_range)
    ax.set_ylim(mid_y - max_range, mid_y + max_range)
    ax.set_zlim(mid_z - max_range, mid_z + max_range)

    plt.show()
    t_prev = t_current
    print(f"Время выполнения: {time.time() - startTime:.3f} сек\n")
    for i in range(3):
        print([ float(v[i][0][0].subs(subs_dict)),
                float(v[i][1][0].subs(subs_dict)),
                float(v[i][2][0].subs(subs_dict))])
        t_sym = 'T_' + str(i)
        print([float(w[i][0].subs(t_sym, t_current[i])),
              float(w[i][1].subs(t_sym, t_current[i])),
              float(w[i][2])])
    
    J_pass = np.array([[0]])
    J_act = np.array([0])