import random
import time
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_heart_frame(frame):
    frames = [
        """
          **    **  
         ******  ****** 
        **************
        **  ******  **
        **   ****   **
         **        **
          **      **
           **    **
            **  **
             ****
        """,
        """
          **    **  
         **  **  **  ** 
        **    ****    **
        **   ******   **
        **  ********  **
         **  ******  **
          **  ****  **
           **      **
            **    **
             **  **
              ****
        """
    ]
    print(frames[frame])

def pumping_heart_animation():
    for _ in range(10):
        clear_screen()
        print_heart_frame(0)
        time.sleep(0.5)
        clear_screen()
        print_heart_frame(1)
        time.sleep(0.5)

def generate_password():
    # Generates a random 3-digit password
    print("Hii darling, this is for u so that u dont feel single anymore!!")
    print("Do you Know who is the hottest person here??")
    return str("me")

def hacking_game():
    print("Welcome to the Hacking Challenge!")
    print("Your mission is to guess the correct password to unlock the final message.")
    print("You have 3 attempts. Good luck!\n")

    password = generate_password()
    attempts = 3

    while attempts > 0:
        guess = input(f"Enter your guess ({attempts} attempts left): ")

        if guess == password:
            print("\nAccess Granted!")
            print("Congratulations! You have unlocked the secret message.\n")
            print("*********************************************")
            print("*                                           *")
            print("*   I LOVE YOU! Will you be my Valentine?   *")
            print("*                                           *")
            print("*********************************************")
            break
        else:
            print("Access Denied. Try again.\n")
            attempts -= 1
            def clear_screen():
                os.system('cls' if os.name == 'nt' else 'clear')

def print_heart_frame(frame):
    frames = [
        """
          **    **  
         ******  ****** 
        **************
        **  ******  **
        **   ****   **
         **        **
          **      **
           **    **
            **  **
             ****
        """,
        """
          **    **  
         **  **  **  ** 
        **    ****    **
        **   ******   **
        **  ********  **
         **  ******  **
          **  ****  **
           **      **
            **    **
             **  **
              ****
        """
    ]
    print(frames[frame])

def pumping_heart_animation():
    for _ in range(10):
        clear_screen()
        print_heart_frame(0)
        time.sleep(0.5)
        clear_screen()
        print_heart_frame(1)
        time.sleep(0.5)

    if attempts == 0:
        print("You've run out of attempts.")
        print("Ohh my love ur best But onu sollura nee valaka full ahh single dha daa Erume...Betterluck next time!")

if __name__ == "__main__":
    hacking_game()
