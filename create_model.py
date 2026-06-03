import mujoco
import mujoco.viewer
import numpy as np
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt

class Manipulator():
    def __init__(self, path='manipulator.xml'):
        self.path = path
        self.model = mujoco.MjModel.from_xml_path(path)
        self.data = mujoco.MjData(self.model)
    
    '''
    r - радиус 
    beta - угол по Oz
    alpha - угол по Ox
    константы:
    h - высота половины шарнира
    '''
    def change_params(self,
        r = .03,
        beta_1 = -80,
        beta_2 = 36,
        alpha = 55
        ):

        root = ET.parse(self.path).getroot()

        beta_1 = np.deg2rad(beta_1)
        beta_2 = np.deg2rad(beta_2)
        alpha = np.deg2rad(alpha)
        _h = .005

        # # расчет pos и euler
        r_ = r + _h/2
        rr_ = r - _h/2
        poses = [[r_*np.sin(beta_1), 0, -r_*np.cos(beta_1)],
                [-rr_*np.sin(beta_2), 0, rr_*np.cos(beta_2)]]
        euleres = [[0, -beta_1, 0],
                [0, -beta_2, 0]]

        for geom in root.findall('.//geom'):
            if geom.get('name') is not None and 'joint_00' in geom.get('name'):
                geom.set('pos', f'{poses[0][0]} {poses[0][1]} {poses[0][2]}')
                geom.set('euler', f'{euleres[0][0]} {euleres[0][1]} {euleres[0][2]}')
            elif geom.get('name') is not None and 'joint_01' in geom.get('name'):
                geom.set('pos', f'0 0 {_h}')
            elif geom.get('name') is not None and 'joint_11' in geom.get('name'):
                geom.set('pos', f'{poses[1][0]} {poses[1][1]} {poses[1][2]}')
                geom.set('euler', f'{euleres[1][0]} {euleres[1][1]} {euleres[1][2]}')

        for body in root.findall('.//body'):
            if body.get('name') is not None and 'link_1' in body.get('name'):
                body.set('pos', f'{poses[0][0]} {poses[0][1]} {poses[0][2]}')
                body.set('euler', f'{euleres[0][0]} {euleres[0][1]} {euleres[0][2]}')
            elif body.get('name') == 'link_01':
                body.set('euler', f'0 0 2.0943951023931953')
            elif body.get('name') == 'link_02':
                body.set('euler', f'0 0 -2.0943951023931953')

            elif body.get('name') == 'sup_00':
                body.set('euler', f'0 0 {alpha}')
            elif body.get('name') == 'sup_01':
                body.set('euler', f'0 0 {alpha + 2*np.pi/3}')
            elif body.get('name') == 'sup_02':
                body.set('euler', f'0 0 {alpha + 4*np.pi/3}')
            elif body.get('name') is not None and 'link_2' in body.get('name'):
                body.set('pos', f'{poses[1][0]} {poses[1][1]} {poses[1][2]}')
                body.set('euler', f'{euleres[1][0]} {euleres[1][1]} {euleres[1][2]}')

        tree = ET.ElementTree(root)
        tree.write(self.path)
        self.model = mujoco.MjModel.from_xml_path(self.path)
        self.data = mujoco.MjData(self.model)

    def velocity(self, joint_name):

        joint_id = mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_JOINT, joint_name)
        if joint_id != -1:
            dof_addr = self.model.jnt_dofadr[joint_id]
        
            if self.model.jnt_type[joint_id] == mujoco.mjtJoint.mjJNT_HINGE:
                velocity = self.data.qvel[dof_addr]
                return velocity
        else:
            return None
    
    def vel_id(self, joint_name):

        joint_id = mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_JOINT, joint_name)
        if joint_id != -1:
            dof_addr = self.model.jnt_dofadr[joint_id]
        
            if self.model.jnt_type[joint_id] == mujoco.mjtJoint.mjJNT_HINGE:
                return dof_addr
        else:
            return None
        
    def pos_id(self, joint_name):

        joint_id = mujoco.mj_name2id(self.model, mujoco.mjtObj.mjOBJ_JOINT, joint_name)
        if joint_id != -1:
            dof_addr = self.model.jnt_qposadr[joint_id]
            return dof_addr
        else:
            return None
        
    def check_velocity(self, in_velocitiy=None, end_velocities=None):
        flag_sing = False
        for velocity in end_velocities:
            rate = (velocity+1e-5)/(in_velocitiy+1e-5)
            rate = np.abs(rate)
            if rate > 1e+2:
                flag_sing = True
            if rate < 1e-2:
                flag_sing = True
        return flag_sing

    def check_collision(self):
        return self.data.ncon != 0

    def check_jointrange(self, q_0, q_1, q_2):
        return (np.abs(q_0)>np.pi/4) and (np.abs(q_1)>np.pi/4) and (np.abs(q_2)>np.pi/4)

    def plot(self, points):
        fig = plt.figure(figsize=(16, 12))
        ax1 = fig.add_subplot(231, projection='3d')
        scatter = ax1.scatter(points[0], points[1], points[2], s=5, alpha=0.8)
        ax1.set_title('End effector poses')
        ax1.set_xlabel('X')
        ax1.set_ylabel('Y') 
        ax1.set_zlabel('Z')
        plt.show()

    def mesh(self, num_points=1000):
        A = 0
        w = 5
        ox = []
        oy = []
        oz = []
        points = []
        for t in range(num_points):
            A += .00157
            x = A*np.sin(w*t)
            ox.append(x)
            y = A*np.cos(w*t)
            oy.append(y)
            oz.append(0.0)
            points.append([x, y, 0.0])
        return points

t = []
q1 = []
q2 = []
q3 = []
qsum = []
if __name__ == '__main__':
    man = Manipulator()
    man.change_params()
    man.data.qpos[0] = 0.2*np.sin(0)
    man.data.qpos[1] = 0.2*np.sin(np.pi/2)
    man.data.qpos[2] = 0.2*np.sin(np.pi)
    with mujoco.viewer.launch_passive(man.model, man.data) as viewer:
        with mujoco.Renderer(man.model, 400, 600) as renderer:
            while man.data.time<10000000:
                # man.data.ctrl[0] = 0.2*np.sin(man.data.time*30)
                # man.data.ctrl[1] = 0.2*np.sin(man.data.time*30 + np.pi/3)
                # man.data.ctrl[2] = 0.2*np.sin(man.data.time*30 + 2/3*np.pi)
                # print(np.array(end_poses).squeeze().T)
                # plot(np.array(end_poses).squeeze().T)
                t.append(man.data.time)
                q1.append(man.data.qfrc_actuator[0]/100)
                q2.append(man.data.qfrc_actuator[4]/100)
                q3.append(man.data.qfrc_actuator[2]/100)
                qsum.append((np.abs(man.data.qfrc_actuator[0]) + np.abs(man.data.qfrc_actuator[1]) + np.abs(man.data.qfrc_actuator[2]))/100)

                mujoco.mj_step(man.model, man.data)
                viewer.sync()

q1 = np.array(q1)
q2 = np.array(q2)
q3 = np.array(q3)
qsum = np.array(qsum)

plt.figure()
plt.plot(t, q1, label='q1')
plt.plot(t, q2, label='q2')
plt.plot(t, q3, label='q3')
plt.plot(t, qsum, label='qsum')
plt.xlabel('t')
plt.ylabel('frc')
plt.legend()
plt.grid(True)
plt.show()