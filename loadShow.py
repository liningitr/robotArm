import pybullet as p
import pybullet_data
import time
import os

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.loadURDF("plane.urdf")

robot = p.loadURDF(
    os.path.abspath("urdf\kinova_mh7.urdf"),
    useFixedBase=True
)

# Optional: print joints
print("Robot joint info:")
for i in range(p.getNumJoints(robot)):
    print(p.getJointInfo(robot, i)[1])

while True:
    p.stepSimulation()
    time.sleep(1/240)