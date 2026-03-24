import serial
import time
from three_axis_stage import threeAxisStage

# stepnox_center=-21400
# stepnoy_center=27600
#we measured a distance of 31.3cm for 50000 steps in x directions
revperm_=50000/0.313
# distx_center=stepnox_center/revperm_
# disty_center=stepnoy_center/revperm_

distx_center = 0.2
disty_center = 0.2
distz_center = 0.2

if __name__=="__main__":
    stage=threeAxisStage(revperm=revperm_,port="/dev/ttyACM0")
    time.sleep(1)
    stepcount=5000
    # set the delay between steps to 100us
    stage.setdelayus(100)
    
    #go to upper z limit
    stage.movedz(distz_center*2)
    
    #center ys
    stage.movedy(disty_center*2)
    stage.movedy(-disty_center)
 
    #center x
    stage.movedx(distx_center*2)
    stage.movedx(-distx_center)
    
    #center z
    stage.movedz(-distz_center)
    
    stage.reset_origin()