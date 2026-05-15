#Drive the stage in a circle with a given diameter in selected axes 

from __future__ import absolute_import, division, print_function
from builtins import *  # @UnusedWildImport
from std_msgs.msg import Float32MultiArray
#from mdriver.msg import Status
import rclpy
from rclpy.node import Node
import time
#from mdriver_py.mdriver_node import MDriverNode
import numpy as np
import matplotlib.pyplot as plt
import pickle as pkl
from three_axis_stage import threeAxisStage
from utilities import get_zigzag_pattern
import os
from stat import S_IREAD, S_IRGRP, S_IROTH
import time
import os

#we measured a distance of 31.3cm for 50000 steps in x directions
revperm_=50000/0.313
def main():
    stage=threeAxisStage(revperm=revperm_,port="/dev/ttyACM0")
    time.sleep(1)
    stepcount=5000
    #set the delay between steps to 100us
    stage.setdelayus(100)

    r = 10e-3
    n = 100
    dim1 = 0
    dim2 = 1
    phis = np.linspace(0,2*np.pi,n, endpoint=False)




    circ = np.zeros([n,3])
    circ[:,dim1] = r*np.sin(phis)
    circ[:,dim2] = r*np.cos(phis)

    def moveV(v):
        stage.movex(v[0])
        stage.movey(v[1])
        stage.movez(v[2])

    moveV(circ[0,:])

    time.sleep(2)
    i = 0

    try:
        while True:
            i = (i+1)%n
            moveV(circ[i,:])
    except KeyboardInterrupt:
        print("Stopped by keyboard interrupt")
    finally:
        print("Returning to origin")
        moveV([0,0,0])

if __name__ == "__main__":
    main()