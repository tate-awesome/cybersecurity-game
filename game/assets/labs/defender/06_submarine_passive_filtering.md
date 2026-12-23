# Defender Lab 6: Submarine Passive Filtering

## Overview

A cyber system that has a physical model is advantaged by the ability to compare the cyber system to physics equations that govern the model itself. One such way of harnessing this idea is predictive filtering. Predictive filters allow a cyber system to consume the current system parameters and use them to predict the next actions of the system. This prediction is then compared to what the system actually does, and the difference is used as an error. This error can be monitored by human operators or computer systems to flag any possible errors in the system. The Cyber-ICS system's Submarine model utilizes an extended Kalman filter to execute this task. The extended filter runs on the server and checks the submarine's position and heading. Two separate 1-dimensional Kalman filters on the submarine check the speed and rudder commands it receives. An Extended Kalman Filter is a state prediction algorithm used when a system does not behave in a linear manner. This filter takes in information at step x[n] and computes a predicted x[n+1]. The Extended Kalman Filter can make an educated guess regarding the next step by leveraging past state information, known statistical likelihoods of the system, and a local linear approximation of nonlinear behavior.

Throughout this lab focus on the following topics:

- What makes this filter passive or extended
- What are the error flags monitoring
- How does noise affect the system
- How is the filter used for security and control-stability

*Written responses are required for every prompt marked REQUIRED QUESTION.*

## Pre-Lab Requirements

The user must have completed *Defender Lab: HVAC System, Defender Lab: Submarine System, Defender Lab: HVAC Encryption, Defender Lab: Submarine Encryption,* and *Defender Lab: HVAC Passive Filtering*.

## Lab Procedures

1. Go to device's Wi-Fi and connect to ***AP-Config***
2. Open the CYBER-ICS application
3. Select the pulldown menu on the top right & select ***Open AP-Config Page***

**Need a refresher?** The app's Guide has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **Connecting to the Access Point**.

4. Return to the app & Select ***Start ->***
5. Scroll to ***Defender Lessons*** & select ***6. Defender: Submarine Passive Filtering***
6. Read the ***Summary*** & ***Objectives*** section of this lesson
7. Look to the bottom of the page and click ***Open ->***. When the workspace opens, press ***Start*** on the ***AP Poll*** card in the ***Actions*** panel and wait for it to show Connected.
8. Go to your browser where the access point page is now open. If Operation Mode at the top of the page does not say SUBMARINE, press ***→ SUBMARINE***
9. Navigate to the Submarine page and set a new target set point
10. Go back to the application workspace and observe the movement of the submarine
11. Repeat steps 9 & 10 multiple times to become familiar with the system response

### Linearization Background Information

A normal Kalman Filter assumes that the system equations are linear. This becomes inaccurate due to many real systems being nonlinear. For example, turning motion, air resistance, and sensors that measure angles or distance do not always change in a straight-line relationship. The Extended Kalman Filter handles this by calculating the slope of each nonlinear equation near the current estimate. This local slope is called a Jacobian. The Jacobian uses the filter's last prediction to create a linearized version of the system for the Kalman Filtering process to use in predicting the next step.

### Components of the Extended Kalman Filter

**State Vector:** The group of values that describe the condition of the system. For a moving car, the state vector might contain position, speed, and acceleration.

**State Transition Function:** The nonlinear equation used to predict how the state changes from x[n] to x[n+1]. In simpler terms, this is the equation that is used to model change in a system.

**Measurement Function:** The nonlinear equation that predicts what the sensor should measure for a given state.

**Process Covariance:** The covariance (the amount that the changes in one variable's variance affects another variable's variance) of state values which deviate from the expected behavior of a system due to non-idealized results. For example, a car model may ignore small changes in tire friction or wind resistance.

**Measurement Covariance:** The covariance of sensor readings which deviate from the real values of the system due to errors in measurement. For example, a distance sensor might read 8.3 m when the obstacle is actually 8 m away.

**Estimate Error Covariance:** The filter's current estimate of the uncertainty in every state value and the relationship between those uncertainties.

**State Transition Jacobian:** A matrix of local slopes derived from the state transition function. It describes how a small change in one state value is expected to affect every predicted state value.

**Measurement Jacobian:** A matrix of local slopes derived from the measurement function. It describes how a small change in the state is expected to affect the sensor measurement. The Cyber-ICS submarine measures its position and heading directly, so its Measurement Jacobian is the identity matrix.

**Kalman Gain:** A matrix that is derived to regulate how much the filter trusts new measurements compared to its own prediction.

**State Estimate:** The predicted collection of system values at x[n+1] given the previous estimate at x[n].

### Mathematics of the Extended Kalman Filter

The Extended Kalman Filter iterates off of itself. For the sake of this explanation we will observe a single iteration. To give context to the state we are predicting, we will look at a car moving forward where position and speed are tracked. The car model may include a nonlinear effect such as aerodynamic drag, and the sensor may convert the state into a nonlinear distance measurement. Note that this algorithm uses advanced linear algebra tools that will not be addressed for the sake of this explanation.

First, use the nonlinear state transition function to predict the new state.

![Predicted state: x̂ₖ⁻ = f(x̂ₖ₋₁, uₖ)](images/06_1_predicted_state.png)

OR

***Predicted State = f (Previous State Estimate, Control Input)***

Next, calculate the State Transition Jacobian at the previous estimate.

![State Transition Jacobian: Fₖ = ∂f/∂x at x̂ₖ₋₁](images/06_2_state_transition_jacobian.png)

Use the State Transition Jacobian to predict the new Estimate Error Covariance.

![Predicted covariance: Pₖ⁻ = Fₖ Pₖ₋₁ Fₖᵀ + Qₖ](images/06_3_predicted_covariance.png)

Then, use the predicted state to calculate what the sensor is expected to measure. The difference between the real measurement and this predicted measurement is called the measurement residual.

![Measurement residual: yₖ = zₖ − h(x̂ₖ⁻)](images/06_4_measurement_residual.png)

OR

***Measurement Residual = Current Measurement - Predicted Measurement***

Calculate the Measurement Jacobian at the predicted state.

![Measurement Jacobian: Hₖ = ∂h/∂x at x̂ₖ⁻](images/06_5_measurement_jacobian.png)

The Jacobian is then used with the covariance values to calculate the Kalman Gain.

![Kalman Gain: Kₖ = Pₖ⁻ Hₖᵀ (Hₖ Pₖ⁻ Hₖᵀ + Rₖ)⁻¹](images/06_6_kalman_gain.png)

Use the Kalman Gain and the measurement residual to correct the State Estimate.

![Updated state estimate: x̂ₖ = x̂ₖ⁻ + Kₖ yₖ](images/06_7_updated_state.png)

OR

***Updated State Estimate = Predicted State + Kalman Gain \* Measurement Residual***

Finally, retrain the Estimate Error Covariance so that it reflects the information gained from the new measurement.

![Updated covariance: Pₖ = (I − Kₖ Hₖ) Pₖ⁻](images/06_8_updated_covariance.png)

Notice that the filter requires a good starting guess for both the State Estimate and the Estimate Error Covariance. Another point to analyze is the fact that after finding the State Estimate, which is ultimately the value we want, we still need to retrain our Estimate Error Covariance. The State Transition and Measurement Jacobians must also be recalculated at each iteration because the slope of a nonlinear function changes as the system moves. This process adds to itself each iteration to track its progress.

- **REQUIRED QUESTION: What does an extended Kalman filter do?**
- **REQUIRED QUESTION: What is the difference between a one-dimensional Kalman filter and an extended Kalman filter?**
- **REQUIRED QUESTION: How does the extended Kalman filter predict submarine movement?**

12. Go to ***Submarine Settings***' ***Sensor Noise Variance*** & ***Kalman Expected Sensor Variance***
    1. Make the ***Sensor Noise Variance*** very high
    2. Make the ***Kalman Expected Sensor Variance*** very low (about 0.5)
    3. Observe the ***SUBMARINE ERROR DETECTION FLAGS***
    4. Make both of the variances the same at any point on the slider
    5. Observe the change in the ***SUBMARINE ERROR DETECTION FLAGS***
13. Using your knowledge from the lab contents and readings answer the following:

- **REQUIRED QUESTION: How does the filter's prediction of noise affect the accuracy of the state flag?**
- **REQUIRED QUESTION: What does the state detection flag monitor?**
- **REQUIRED QUESTION: How does noise affect the accuracy of the detection system?**

14. In the ***Filters*** panel select ***Reset Filters***

### Kalman Filter as a Passive Filter

A passive cyber-physical security filter observes sensor and system data to detect unusual behavior without directly controlling the physical system. It may alert operators when it sees a possible attack or malfunction, but it does not change actuator commands, shut down equipment, or otherwise interfere with the system's operation. In the Cyber-ICS platform, the error detection flags are the passive part of the Kalman filter. While the filter is on, it also smooths the values used by the control loop, which is an active role. When it is toggled off, both the filtering and the flags stop. The simulation also makes the heading sensor much noisier while the filter is off.

15. In the ***Flags*** panel select ***Toggle Kalman Filter*** so that it is off
16. Follow steps 9 & 10 multiple times
17. Using your knowledge from the lab contents and readings answer the following:

- **REQUIRED QUESTION: What is passive filtering?**
- **REQUIRED QUESTION: How can the filter detect spoofed sensor inputs?**
- **REQUIRED QUESTION: How can an extended Kalman filter be used for more than just thresholding error detection?**
- **REQUIRED QUESTION: How does removing filtering from a noisy system affect its control loop?**

18. In the ***Flags*** panel select ***Toggle Kalman Filter*** so that it is on
19. Go to the ***Filters*** panel and move the sliders for ***Rudder Error Threshold*** & ***Speed Error Threshold***
    1. Raise the ***Rudder & Speed Error Thresholds*** to their max & set a new target on the Submarine page
    2. Observe how the ***Speed & Rudder Filtering Threshold*** flag behaves
    3. Lower the ***Speed & Rudder Error Threshold*** to its minimum & set a new target on the Submarine page
    4. Observe how the ***Rudder & Speed Filtering Threshold*** flags behaves
20. Using your knowledge from the lab contents and readings answer the following:

- **REQUIRED QUESTION: What does the Speed Filtering Threshold monitor?**
- **REQUIRED QUESTION: What does the Rudder Filtering Threshold monitor?**

21. Continue to configure the variables discussed in this lab
    1. Ensure you can answer all questions posed at the beginning of the lab
