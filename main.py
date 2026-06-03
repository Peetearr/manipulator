from create_model import Manipulator
from scipy.optimize import differential_evolution
import mujoco
import matplotlib.pyplot as plt

function_values_history = []
best_solution_history = []

def objective_function(x):
    """Целевая функция для минимизации
       x = [r, beta1, beta2, alpha]"""
    w1 = 1
    w2 = 0
    
    model = Manipulator()
    model.change_params(x[0], x[1], x[2], x[3])
    points = model.mesh(num_points=1000)
    in_vel = 1
    end_poses = []
    for point in points:
        in_0 = point[0]
        in_1 = point[1]
        in_2 = point[2]

        model.data.qpos[model.pos_id('ball_0')] = in_0
        model.data.qpos[model.pos_id('ball_1')] = in_1
        model.data.qpos[model.pos_id('ball_2')] = in_2

        model.data.qvel[model.vel_id('ball_0')] = in_vel
        model.data.qvel[model.vel_id('ball_1')] = in_vel
        model.data.qvel[model.vel_id('ball_2')] = in_vel
        mujoco.mj_step(model.model, model.data)

        vels = []
        vels.append(model.velocity('second_0'))
        vels.append(model.velocity('second_1'))
        vels.append(model.velocity('second_2'))
        vels.append(model.velocity('joint_00_1'))
        vels.append(model.velocity('joint_00_2'))
        vels.append(model.velocity('joint_00_3'))
        if not model.check_velocity(in_vel, vels) and\
            not model.check_jointrange(model.data.qpos[model.pos_id('joint_00_1')],\
                                        model.data.qpos[model.pos_id('joint_00_2')],\
                                        model.data.qpos[model.pos_id('joint_00_3')])\
            and not model.check_collision():
            site_id = mujoco.mj_name2id(model.model, mujoco.mjtObj.mjOBJ_SITE, 'plate')
            end_poses.append([model.data.site_xpos[site_id].copy()])

    '''В целевой функции требуется минимизировать
       габариты манипулятора и увеличить его
       рабочую область'''
    # print(len(end_poses), x[0], model.check_collision())
    return -w1*len(end_poses) + w2*x[0]

def callback_function(xk, convergence):
    """
    xk : текущее лучшее решение
    convergence : значение сходимости
    """
    current_value = objective_function(xk)
    function_values_history.append(current_value)
    best_solution_history.append(xk.copy())
    return False

# x = [r, beta1, beta2, alpha]
bounds = [(.01, .1), (-90, 0), (0, 90), (10, 110)]

result = differential_evolution(
    objective_function,
    bounds,
    maxiter=100,
    popsize=15,
    mutation=(0.5, 1.5),
    recombination=0.7,
    seed=42,
    callback=callback_function, 
    disp=True
)

print(f"Оптимальное решение: {result.x}")
print(f"Значение функции: {result.fun}")
print(f"Количество итераций: {result.nit}")
print(f"Успех: {result.success}")

t = list(range(len(function_values_history)))
plt.plot(t, function_values_history)
plt.show()