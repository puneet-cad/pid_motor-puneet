# PID control of a simulated motor

A beginner Python project that uses PID to bring a pretend motor to a speed of 120 RPM.
No real motor or hardware is needed.

## What is PID?

PID is a way to reach a target and stay there. It looks at the **error**:

    error = target speed - current speed

It then decides how much voltage to give the motor using three parts.

- **P (proportional)** looks at the error right now. A bigger error gives a bigger push.
- **I (integral)** adds up errors over time. It closes a gap that stays for a while.
- **D (derivative)** looks at how fast the error changes. It softens sudden changes.

`Kp`, `Ki` and `Kd` are the **gains**. They set how strong each part is.

## How the code works

The program repeats these steps 300 times, once every 0.01 s (3 seconds in total):

1. Find the error.
2. Calculate the voltage using P, I and D.
3. Keep the voltage between 0 and 12 V.
4. Update the motor speed.
5. Save the time and speed for the graph.

## The simulated motor

    rpm = rpm + (20 * voltage - rpm) * dt / 0.5

The motor heads towards a speed of 20 × voltage, a little at each step, like a real
motor speeding up gradually. These numbers are chosen for practice and are not
measured from a real motor.

## How to run

1. Install Python.
2. Install the graph library: `pip install matplotlib`
3. Run: `python pid_motor.py`

## Result

![PID motor graph](gains_rpm_pid.png)

The dashed line is the target. The other lines show three sets of gains. Set 1 does
not reach the target in 3 seconds, Set 2 is fast but overshoots, and Set 3 is the
smoothest.

## Try it yourself

Change one gain at a time, run the program again and see how the graph changes.
