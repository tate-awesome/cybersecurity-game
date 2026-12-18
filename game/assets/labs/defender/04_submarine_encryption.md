# Defender Lab 4: Submarine Encryption

## Overview

The cornerstone of wireless communication is encryption. This tool is utilized in many communication systems and allows for the safe transfer of data. Encryption tools allow information to be hidden for everyone except the desired communicators. To understand the basic principles of encryption, the Submarine system utilizes a simple symmetric cipher called an XOR cipher. An XOR cipher is a simple encryption technique that uses the bitwise exclusive OR (XOR) operation to transform plaintext into ciphertext. It applies a key to the data, where each bit of the plaintext is combined with a corresponding bit of the key to produce the encrypted output. Because the same operation with the same key reverses the process, it is classified as a form of symmetric cryptography.

Throughout this lab focus on the following topics:

- Asymmetric vs symmetric ciphers
- ASCII to binary conversion
- What encryption does to the system

*Written responses are required for every prompt marked REQUIRED QUESTION.*

## Pre-Lab Requirements

The user must have completed *Defender Lab: HVAC System, Defender Lab: Submarine System*, and *Defender Lab: HVAC Encryption*.

## Lab Procedures

1. Go to device's Wi-Fi and connect to ***AP-Config***
2. Open the CYBER-ICS application
3. Select the pulldown menu on the top right & select ***Open AP-Config Page***

**Need a refresher?** The app's Guide has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **Connecting to the Access Point**.

4. Return to the app & Select ***Start ->***
5. Scroll to ***Defender Lessons*** & select ***4. Defender: Submarine Encryption***
6. Read the ***Summary*** & ***Objectives*** section of this lesson
7. Look to the bottom of the page and click ***Open ->***. When the workspace opens, press ***Start*** on the ***AP Poll*** card in the ***Actions*** panel and wait for it to show Connected.
8. Go to your browser where the access point page is now open. If Operation Mode at the top of the page does not say SUBMARINE, press ***→ SUBMARINE***
9. Navigate to the Submarine page and set a new target coordinate point
10. Go back to the application workspace and observe the movement of the submarine
11. In the ***Actions*** pane fill out the ***ARP Spoof*** fields ***Target IP 1*** & ***Target IP 2***
    1. The target and host IPs can be identified with an NMAP action
    2. The NMAP readout will have your local IP, the access point IP (ends with a 1), and two other addresses: the target and host

**Need a refresher?** The app's Guide has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **ARP Spoof**.

12. Once the IPs are entered, select ***Start*** on the ***ARP Spoof*** card and wait for its dot to turn green. Then select ***Start*** on the ***Traffic Sniff*** panel
13. Observe the ***Sniffed Submarine Map*** on the bottom right of the page
    1. This is what a bad actor can view from our system

### XOR Operator

The XOR (ex-or) operator is a bitwise operator between two bits that determines an on-off (1,0) output based on the configuration of input 1 and input 2. The following table shows this relationship.

| INPUT 1 | INPUT 2 | OUTPUT |
|---|---|---|
| 1 | 1 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 0 | 0 | 0 |

The idea behind the XOR operator is that the output is on (1) if and only if input 1 is different from input 2.

### Symmetry of XOR Operator

The characteristic of the XOR operator that allows it to be used as a cipher is as follows (Note ⊕ is the XOR operator). Consider that A is the original data in binary form, B is the key for the cipher in binary form, and C is the binary "hidden" data.

**A ⊕ B = C**

**C ⊕ B = A**

This means that site 1 can send information A XOR operated by a shared key B to site 2. Site 2 can then XOR operate that information C with the shared key B to extract the original information A. This means that if a bad actor was able to view the communicated value they would only receive the skewed data C.

### Asymmetric Cipher

An asymmetric cipher is an encryption method that uses two related keys instead of one shared key. One key, called the public key, can be shared openly and is used to lock or encrypt information. The other key, called the private key, is kept secret by its owner and is used to unlock or decrypt that information. This lets someone securely send a message without both sites needing to secretly exchange the same key beforehand. This is a highly technical form of encryption that is not easily understood without advanced analysis and therefore is not a good tool to understand the general purpose of encryption. For the previously listed reasons, this form of encryption is not mentioned throughout the Cyber ICS system.

### Binary Conversion

To be able to utilize digital operators such as XOR we need to understand how binary values work. Computers can only store information in the form of something being on (1) or off (0). This stands as the basis for the need of binary values. Engineers needed to be able to take these two states and convert them into usable numbers. To do this we start with a base value of 2 and as we move from right to left we raise each number to a power starting at 0. This is visualized below. Be aware that the number of values that can be stored is dependent upon hardware. The term 8-bit or 16-bit refers to storage of up to 8-16 binary placeholders.

| 2⁹ | 2⁸ | 2⁷ | 2⁶ | 2⁵ | 2⁴ | 2³ | 2² | 2¹ | 2⁰ |
|---|---|---|---|---|---|---|---|---|---|

This logic is used by lining up your bit value (1,0) and if the value is 1 you add the placeholder value to the sum and if it is 0 the value is ignored. For example.

| 2⁹ | 2⁸ | 2⁷ | 2⁶ | 2⁵ | 2⁴ | 2³ | 2² | 2¹ | 2⁰ |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |

We have the value of 1 in the column associated with 2⁵, 2², and 2¹. This means that our real value is 2⁵ + 2² + 2¹. This equation results in the number 38.

### Practical Application

Let's say we are a submarine and we want to share our speed to COMSUBPAC. We have agreed with COMSUBPAC that our shared key is 101001. This means that our speed will be A, our shared key is B, and we will send some value C to COMSUBPAC. At the time of transmission our submarine is going 25 knots.

| 2⁵ | 2⁴ | 2³ | 2² | 2¹ | 2⁰ |
|---|---|---|---|---|---|
| 0 | 1 | 1 | 0 | 0 | 1 |

By picking our first value as the largest power of 2 that is less than 25 and working backwards we get a binary conversion for 25, proved by the equation 25 = 2⁴ + 2³ + 2⁰. This means that our speed value A = 011001 in binary. Now it is time to create C using our XOR operator with our key B. This process is shown below.

| | | | | | | |
|---|---|---|---|---|---|---|
| **A (REAL SPEED)** | 0 | 1 | 1 | 0 | 0 | 1 |
| **B (BINARY KEY)** | 1 | 0 | 1 | 0 | 0 | 1 |
| **XOR OPERATION** | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ |
| **C (HIDDEN VALUE)** | 1 | 1 | 0 | 0 | 0 | 0 |

Using this process we know that we will send the binary value C = 110000 to COMSUBPAC. On COMSUBPAC's end, they will need to use the XOR operator once again upon the value C to extract the true speed value of the submarine. This process is shown below.

| | | | | | | |
|---|---|---|---|---|---|---|
| **C (HIDDEN VALUE)** | 1 | 1 | 0 | 0 | 0 | 0 |
| **B (BINARY KEY)** | 1 | 0 | 1 | 0 | 0 | 1 |
| **XOR OPERATION** | ↓ | ↓ | ↓ | ↓ | ↓ | ↓ |
| **A (REAL SPEED)** | 0 | 1 | 1 | 0 | 0 | 1 |

Using our binary rules we can convert our extracted real speed into the form of an equation. This equation is as follows A = 2⁰ + 2³ + 2⁴ = 25. Knowing our transmitted number corresponds to a speed in knots, COMSUBPAC now knows we are moving at 25 knots.

## Cyber-ICS ASCII to Binary

The following information is specific to the Cyber-ICS system and is not used universally for all cyber systems. At this point you should answer the following questions:

- **REQUIRED QUESTION: What is the difference between an asymmetric and symmetric cipher?**
- **REQUIRED QUESTION: How does an XOR cipher generally work?**
- **REQUIRED QUESTION: What values in the Submarine system are encrypted during communication?**

The goal of this text is to be able to answer the following question:

- **REQUIRED QUESTION: How does the cyber-ICS system convert the user ASCII key to a binary cipher key?**

ASCII characters are letters, numbers, and symbols represented by standardized numeric codes so computers can store and send text. For this specific system, each character in the user entered key is added to a sum and then converted to a binary number. An example of this process is as follows:

```
User Key = hello

h = 104
e = 101
l = 108
l = 108
o = 111

User Key Sum = 104 + 101 + 108 + 108 + 111 = 532

532 in binary = 1000010100
```

This binary key is what is actually used to XOR operate on the data that is sent between the client and the server. Only the MODBUS messages between them are encrypted. The key itself, the target, and the values reported to the access point are not.

- **REQUIRED QUESTION: Create a 12-character key. For this exercise, convert only the first four characters to binary using the steps above. The system itself uses all 12 characters.**
    - Feel free to use online ASCII charts
    - Feel free to use online integer to binary converters

14. Go to the ***Encryption*** field and enter your full 12-character key in the ***Key*** field, and select ***Start***
15. Now that the data is encrypted view how the ***Sniffed Submarine Map*** has changed. Keep ***ARP Spoof*** and ***Traffic Sniff*** running while you compare.

- **REQUIRED QUESTION: How does the encryption of data change what a bad actor sees?**
- **REQUIRED QUESTION: How does encryption protect submarine communication?**
- **REQUIRED QUESTION: How does the encryption key affect the communication tunnel?**
- **REQUIRED QUESTION: What information can an attacker see before and after encryption?**

16. Press ***Stop*** on the ***Encryption*** field
    1. Observe once more how this changes the data
