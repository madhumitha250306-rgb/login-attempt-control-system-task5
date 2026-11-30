import hashlib
import time


class LoginAttemptControlSystem:

    def __init__(self, max_attempts: int = 3, lockout_duration: int = 30):
        self.max_attempts = max_attempts
        self.lockout_duration = lockout_duration
        # Store demo users with SHA-256 hashed passwords
        self.users = {
            "admin": self._hash_password("Admin@123"),
            "madhumitha": self._hash_password("CyberSec#2026"),
        }
        # Track failed attempts and lockout timestamps per username
        self.failed_attempts = {}
        self.lockout_until = {}

    @staticmethod
    def _hash_password(password: str) -> str:
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def is_locked_out(self, username: str) -> tuple[bool, int]:
        """Check if a user account is currently locked and return remaining seconds."""
        if username in self.lockout_until:
            remaining = int(self.lockout_until[username] - time.time())
            if remaining > 0:
                return True, remaining
            # Lockout expired; reset counters
            del self.lockout_until[username]
            self.failed_attempts[username] = 0
        return False, 0

    def register_user(self, username: str, password: str) -> None:
        if username in self.users:
            print("Error: Username already exists.")
            return
        if len(password) < 6:
            print("Error: Password must be at least 6 characters long.")
            return
        self.users[username] = self._hash_password(password)
        print(f"User '{username}' registered successfully.")

    def authenticate(self, username: str, password: str) -> bool:
        locked, remaining = self.is_locked_out(username)
        if locked:
            print(
                f"[LOCKED] Account '{username}' is temporarily restricted due"
                " to multiple failed attempts."
            )
            print(f"Please try again in {remaining} second(s).")
            return False

        if username not in self.users:
            print("[FAILED] Invalid username or password.")
            return False

        if self._hash_password(password) == self.users[username]:
            # Reset failed attempts on successful login
            self.failed_attempts[username] = 0
            print(f"[SUCCESS] Welcome, {username}! Login granted.")
            return True

        # Increment failed attempt counter
        attempts = self.failed_attempts.get(username, 0) + 1
        self.failed_attempts[username] = attempts
        remaining_tries = self.max_attempts - attempts

        if remaining_tries > 0:
            print(
                f"[FAILED] Incorrect password. {remaining_tries} attempt(s)"
                " remaining before temporary lockout."
            )
        else:
            self.lockout_until[username] = time.time() + self.lockout_duration
            print(
                f"[ALERT] Maximum attempts ({self.max_attempts}) reached!"
                f" Account '{username}' locked for {self.lockout_duration}"
                " seconds."
            )

        return False


def main():
    system = LoginAttemptControlSystem(max_attempts=3, lockout_duration=30)

    print("=== Login Attempt Control System ===")
    print("Demo Accounts -> admin / Admin@123  |  madhumitha / CyberSec#2026")

    while True:
        print("\n1. Login")
        print("2. Register New User")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            system.authenticate(username, password)
        elif choice == "2":
            username = input("New Username: ").strip()
            password = input("New Password: ").strip()
            system.register_user(username, password)
        elif choice == "3":
            print("Exiting system.")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
