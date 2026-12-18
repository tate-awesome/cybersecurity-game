# Defender Lab 5: HVAC Passive Filtering

## Overview

A cyber system that has a physical model is advantaged by the ability to compare the cyber system to physics equations that govern the model itself. One such way of harnessing this idea is predictive filtering. Predictive filters allow a cyber system to consume the current system parameters and use them to predict the next actions of the system. This prediction is then compared to what the system actually does, and the difference is used as an error. This error can be monitored by human operators or computer systems to flag any possible errors in the system. The Cyber-ICS system's HVAC model utilizes a 1-dimensional Kalman filter to execute this task. A Kalman filter is a state prediction algorithm. This filter takes in information at step x[n] and computes a predicted x[n+1]. The Kalman filter can make an educated guess regarding the next step by leveraging past state information and known statistical likelihoods of the system.

Throughout this lab focus on the following topics:

- What makes a filter passive or one dimensional
- What are the error flags monitoring
- How does noise affect the system
- How is the filter used for security and control-stability

*Written responses are required for every prompt marked REQUIRED QUESTION.*

## Pre-Lab Requirements

The user must have completed *Defender Lab: HVAC System, Defender Lab: Submarine System, Defender Lab: HVAC Encryption*, and *Defender Lab: Submarine Encryption*.

## Lab Procedures

1. Go to device's Wi-Fi and connect to ***AP-Config***
2. Open the CYBER-ICS application
3. Select the pulldown menu on the top right & select ***Open AP-Config Page***

**Need a refresher?** The app's Guide has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **Connecting to the Access Point**.

4. Return to the app & Select ***Start ->***
5. Scroll to ***Defender Lessons*** & select ***5. Defender: HVAC Passive Filtering***
6. Read the ***Summary*** & ***Objectives*** section of this lesson
7. Look to the bottom of the page and click ***Open ->***. When the workspace opens, press ***Start*** on the ***AP Poll*** card in the ***Actions*** panel and wait for it to show Connected.
8. Go to your browser where the access point page is now open. If Operation Mode at the top of the page does not say HVAC, press ***→ HVAC***
9. Navigate to the HVAC page and set a new temperature set point for the room
10. Go back to the application workspace and observe the temperature on the graph
11. Repeat steps 9 & 10 multiple times to become familiar with the system response

### Statistics Background Information

The 1-D Kalman filter uses the statistical likelihood of the state measurement being correct to train itself on how much the value should be trusted. The idea is as such: I know there is likely to be this level of error in my system, therefore, I can trust my measurement to this degree. The statistics tool used to make these considerations is the variance.

To derive the variance of a set we need to first find the mean (average) value of the set using the equation below.

**x̄ = (X₁ + X₂ + ... + Xₙ) / n**

Once we know the mean we can calculate the variance which is essentially the average squared distance the data point falls from the mean. The variance is found using the equation below.

**σ² = ((x₁ − x̄)² + (x₂ − x̄)² + ... + (xₙ − x̄)²) / n**

These values will change for each system and can vary for different portions of the same system.

### Components of the 1-Dimensional Kalman Filter

**Value Process Variance**: The variance of data points which deviate from the expected value of a system due to non-idealized results. For example, if you shoot a ball with a cannon you can calculate its trajectory using kinematic equations, but you will have system variance due to ignoring wind resistance.

**Value Measurement Variance**: The variance of data points which deviate from the expected value of your system due to errors in measurement. For example, a robot might have a ground sensor that reads 8.3 cm however the ground is actually 8 cm below.

**Value Error Variance**: The Kalman Filter's own estimate of how uncertain its expected value is. It is calculated from the process variance and the Kalman gain at each step.

**Value Kalman Gain**: The value that is derived to regulate how much the filter trusts new measurements compared to its own prediction.

**Value Estimate**: The predicted output value of your system from x[n+1] given x[n]. The Cyber-ICS HVAC filter predicts that the temperature will stay at its last estimate.

### Mathematics of the 1-D Kalman Filter

The 1D Kalman Filter iterates off of itself, for the sake of this explanation we will observe a single iteration. To give context to the value we are predicting, we will look at a car moving forward where only the speed is tracked.

```
Speed Error Variance = Speed Error Variance + Speed Process Variance * dt (time step)

Speed Kalman Gain    = Speed Error Variance / (Speed Error Variance + Speed Measurement Variance)

Speed Estimate       = Speed Estimate + Speed Kalman Gain * (Measurement - Speed Estimate)

Speed Error Variance = Speed Error Variance * (1 - Speed Kalman Gain)
```

Notice that the filter requires a good starting guess for the estimated speed. Another point to analyze is the fact that after finding the Speed Estimate, which is ultimately the value we want, we still need to retrain our Speed Error Variance. This process adds to itself each iteration to track its progress.

- **REQUIRED QUESTION: What makes the HVAC Kalman filter one-dimensional?**
- **REQUIRED QUESTION: How does the one-dimensional Kalman filter predict the next system state?**

12. In ***HVAC Settings*** find ***Sensor Noise Variance*** & ***Kalman Expected Sensor Variance***
    1. Make the ***Sensor Noise Variance*** very low, and set the ***State Error Threshold*** to about 1
    2. Make the ***Kalman Expected Sensor Variance*** very high
    3. Observe the ***HVAC ERROR DETECTION FLAG***
    4. Make both of the variances the same near the low end of the slider
    5. Observe the change in ***HVAC ERROR DETECTION FLAG***
13. Using your knowledge from the lab contents and readings answer the following:

- **REQUIRED QUESTION: How does the filter's prediction of noise affect the accuracy of the state flag?**
- **REQUIRED QUESTION: What does the state detection flag monitor?**
- **REQUIRED QUESTION: How does moving the State Error Threshold slider affect when this flag lights?**
- **REQUIRED QUESTION: How does noise affect the accuracy of the detection system?**

14. In the ***Filters*** panel select ***Reset Filters***
15. In the ***Flags*** panel select ***Toggle Kalman Filter*** so that it is off
16. Follow steps 9 & 10 multiple times

### Kalman Filter as a Passive Filter

A passive cyber-physical security filter observes sensor and system data to detect unusual behavior without directly controlling the physical system. It may alert operators when it sees a possible attack or malfunction, but it does not change actuator commands, shut down equipment, or otherwise interfere with the system's operation. In the Cyber-ICS platform, the error detection flags are the passive part of the kalman filter. While the filter is on, it also smooths the values used by the control loop, which is an active role. When it is toggled off, both the filtering and the flags stop.

17. Using your knowledge from the lab contents and readings answer the following:

- **REQUIRED QUESTION: What is passive filtering?**
- **REQUIRED QUESTION: How can the filter identify spoofed sensor inputs?**
- **REQUIRED QUESTION: How can a Kalman filter be used for more than just thresholding error detection?**
- **REQUIRED QUESTION: How does removing filtering from a noisy system affect its control loop?**

18. In the ***Flags*** panel select ***Toggle Kalman Filter*** so that it is on
19. Go to the ***Filters*** panel and move the slider for ***State Error Threshold***
    1. Raise the ***State Error Threshold*** to its max & raise the ***Sensor Noise Variance*** while keeping the ***Kalman Expected Sensor Variance*** the same
    2. Observe how the ***State Filtering Threshold*** flag behaves
    3. Lower the ***State Error Threshold*** to about 1 & raise the ***Sensor Noise Variance*** while keeping the ***Kalman Expected Sensor Variance*** the same
    4. Observe how the ***State Filtering Threshold*** flag behaves
20. Continue to configure the variables discussed in this lab
    1. Ensure you can answer all questions posed at the beginning of the lab
