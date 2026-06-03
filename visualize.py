from create_model import Manipulator
import mujoco
import mujoco.viewer
import matplotlib.pyplot as plt
import numpy as np


model = Manipulator()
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
model.plot(np.array(end_poses).squeeze().T)
