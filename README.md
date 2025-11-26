# python_ATM_Demo
A lightweight GUI-based ATM simulator built using Python and Tkinter. Features secure PIN login, account lockout protection, and real-time transaction processing.

🏦 Secure ATM - Python & Tkinter Banking App
Secure ATM is a desktop-based banking simulation interface built with Python. It integrates a robust GUI using Tkinter to simulate real-world ATM operations like secure authentication, deposits, and withdrawals.

🚀 Project Overview
The goal of this project is to create a functional ATM dashboard where users can manage a simulated bank account. It demonstrates core GUI concepts including frame switching, state management, and input validation.

✨ Key Features
🔐 Secure Authentication: Features a masked PIN entry (inputs shown as *) and validates credentials against stored data.

🛡️ Security Lockout: Includes safety logic that automatically blocks the account and closes the application after 3 failed login attempts.

💸 Transaction Management: Users can perform Deposits and Withdrawals with real-time balance updates and error handling for insufficient funds.

⚡ Dynamic Interface: Utilizes pack() and pack_forget() to seamlessly toggle between the Login Screen and the Main Banking Menu without opening new windows.

🛠️ Tech Stack
Language: Python

Frontend/UI: Tkinter (Standard Python GUI Library)

Logic: Custom State Management (Global Variables)

⚙️ Installation & Usage
Clone the repository:

Bash

git clone https://github.com/your-username/python_SECURE_ATM.git
cd python_SECURE_ATM

Verify Python installation:

Ensure you have Python 3.x installed. Tkinter is included with standard Python installations, so no extra pip install is usually required.

Run the application:

Bash

python atm.py

Enter your Credentials:

The app will launch on your desktop.

Use the default test credentials to access the dashboard:

PIN: 1234

Note: The account starts with an initial balance of $5,000 .

📸 Demo
( <img width="406" height="571" alt="Screenshot 2025-11-26 175149" src="https://github.com/user-attachments/assets/8d4690a7-9df9-4aab-9140-0d1b17afd485" /> )
&
( <img width="391" height="554" alt="Screenshot 2025-11-26 175229" src="https://github.com/user-attachments/assets/1facb76c-3e81-4ed1-9b93-f3780e53601b" /> )

Made by [Suresh seervi]
