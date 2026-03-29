# Secure Data Transfer using Image Steganography

## Description

This project provides secure communication by combining:

* AES encryption (to secure data)
* LSB steganography (to hide data inside images)

The message is encrypted and then embedded into an image, making it secure and hidden.

---

## Features

* Encrypts message using AES
* Hides data inside image (LSB)
* Password-based security
* Simple GUI for easy use

---

## Requirements

* Python
* pillow
* pycryptodome

Install using:

```
pip install -r requirements.txt
```

---

## How to Run

Run GUI:

```
python gui.py
```

---

## Usage

### Encode

1. Select input image
2. Enter message and password
3. Click Encode

### Decode

1. Select output image
2. Enter same password
3. Click Decode

---

## Structure

```
project/
├── gui.py
├── main.py
├── assets/
├── crypto/
├── stego/
├── utils/
```

---

## Screenshots
![GUI](home_screen.png)

![Encode](encode.png)

![Decode](decode.png)

## Summary

This project uses encryption and steganography together to provide secure and hidden data transfer.

---

## Author

Your Name
Vamshi 
