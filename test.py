import mujoco 
import mujoco.viewer
import time
import numpy as np
import matplotlib.pyplot as plt

# path = 'manipulator.xml'
# m = mujoco.MjModel.from_xml_path(path)
# d = mujoco.MjData(m)
# w = 2*np.pi*0.1
# A_0 = 1
# A = A_0

# t0 = time.time()
# with mujoco.viewer.launch_passive(m, d) as viewer:
#     with mujoco.Renderer(m, 400, 600) as renderer:
#         while A < 2:
#             t_0 = time.time()
#             t = t_0 - t0
#             # A = A_0 + .01*t
#             d.ctrl[0] = A*np.sin(w*t)
#             d.ctrl[1] = A*np.sin(w*t + np.pi/2)
#             mujoco.mj_step(m, d)
#             viewer.sync()
#             time.sleep(.01 - time.time() + t_0)

# function_values_history = [2, 3, 3, 4]
# t = list(range(len(function_values_history)))
# print(t)
# plt.plot(t, function_values_history)
# plt.show()
print(np.rad2deg(np.atan2(1, 11)))