import matplotlib.pyplot as plt
#Target speed
target_rpm= 120.0
# Time step
dt=0.01
steps=300 # 3 seconds total

#gain set 1
kp1=0.25
ki1=0.05
kd1=0.01

#gain set 2
kp2=0.18
ki2=0.65
kd2=0.03

#gain set 3
kp3=0.22
ki3=0.40
kd3=0.10

def run_motor(kp,ki,kd):
    rpm=0.0
    integral=0.0  # for I of PID
    prev_error=0.0
    prev_error=target_rpm # for D of PID
    rpm_list=[]
    time_list=[]
    for step in range(steps):
        time=step*dt
        # Calculate error
        eror=target_rpm-rpm

        #the three terms of PID
        p=kp*eror
        integral+=eror*dt
        i=ki*integral
        d=(eror-prev_error)/dt*kd   
        voltage=p+i+d

        #voltage has a limit of 0-12 volts
        if voltage>12.0:
            voltage=12.0
        elif voltage<0.0:   
            voltage=0.0

        rpm=rpm+(20*voltage-rpm)*dt/0.5 # motor model
        prev_error=eror
        time_list.append(time)
        rpm_list.append(rpm)
    return time_list,rpm_list

t1,r1=run_motor(kp1,ki1,kd1)
t2,r2=run_motor(kp2,ki2,kd2)    
t3,r3=run_motor(kp3,ki3,kd3)    

# plot both gain sets on the same graph
plt.plot(t1,r1,label=f"Set 1: Kp={kp1}, Ki={ki1}, Kd={kd1}")
plt.plot(t2,r2,label=f"Set 2: Kp={kp2}, Ki={ki2}, Kd={kd2}")
plt.plot(t3,r3,label=f"Set 3: Kp={kp3}, Ki={ki3}, Kd={kd3}")
plt.title('PID Motor Control')  
plt.axhline(target_rpm,linestyle='--',label="Target RPM")
plt.xlabel("Time (sec)")
plt.ylabel("RPM")
plt.legend()
plt.grid(True)
plt.savefig("gains_rpm_pid.png", dpi=150)
print("Saved gains_rpm_pid.png")

