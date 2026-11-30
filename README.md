# Login Attempt Control System

A Python authentication security program developed for the **VirtualWorks Cyber Security Internship** (`task5`). It defends against brute-force password attacks by tracking consecutive failed login attempts and enforcing temporary account lockouts.

## Features
- **Attempt Threshold Enforcement:** Tracks consecutive failed password attempts per user account (default limit: `3` attempts).
- **Temporary Account Lockout:** Automatically restricts access for a configurable cooldown period (`30` seconds) once the failure limit is reached, displaying a live countdown timer.
- **Automatic Reset:** Clears failed attempt counters upon successful authentication or once the lockout period expires.
- **Hashed Credential Storage:** Stores user passwords using `SHA-256` hashing rather than plain text.

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/madhumitha250306-rgb/login-attempt-control-system-task5.git](https://github.com/madhumitha250306-rgb/login-attempt-control-system-task5.git)
   cd login-attempt-control-system-task5
