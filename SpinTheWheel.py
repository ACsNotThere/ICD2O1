"""""""""
Spin the Wheel: Each correct trivia question allows you to spin the wheel.
Topic: Computer Programming (Python)
Score the most points at the end of 10 turns!
"""""""""

import threading
import itertools
import random
import time

# Spinner thread class (threads are mini executable programs in the bigger program)
# Allows for simultaneous running of a text alternator whilst tracking (outside the class)
# how long it needs before it stops running
class Spinner(threading.Thread):
    # Initialize the spinner
    def __init__(self):
        super().__init__(target=self.spin)  # Constructor for thread class
                                            # Parameter points the start() parent function to spin()
        # self.stop_event = threading.Event()
        self.stop_event = False  # Better to use than threading.Event() since this program only uses one thread
        self.spinner = itertools.cycle(["+1 Pt Multi.", "-1 Pt Multi.",
                                        "Double Pt Multi", "Halved Pt Multi",
                                        "(+) Pts", "(-) Pts",
                                        "Streak Power-up", "Double-or-lose Power-up",
                                        "Skip Question", "Nothing"])

    # Stops the spinner by setting the internal flag to true via set()
    # The internal flag is what controls and communicates with threads, false to run and true to stop
    # This uses booleans however, so the above is only for if threading.Event() was used
    def stop(self):
        # self.stop_event.set()
        self.stop_event = True

    # Operates the system print logic of the spinner
    def spin(self):
        # while not self.stop_event.is_set():
        while not self.stop_event:
            current_item = next(self.spinner)  # Accesses next item from the iterable list
            print(current_item, end='')
            time.sleep(0.25)
            print('\b' * len(current_item), end='')  # '\b' corresponds to backspace


questions = [
    "What is the correct syntax of comments in Python?",
    "Which one of these keywords is unique to Python?",
    "Python's syntax is unique for:",
    "Which one of these Python functions is from the time import?",
    "Which of these functions exists for string objects?",
    "Which keyword is used to exit a loop?",
    "Are the boolean keywords 'true'/'false' case-sensitive when initializing a boolean variable?",
    "What does 'print(\"Hello\" + \"World\")' output?",
    "What function is the ** operator similar to?",
    "What data type does the input() function take?"
]

lettered_answers = ["a", "b", "c", "d"]

excluded_indices = []

correct_answer = ""

wheel_guide_asked = False
streak_enabled = False
double_or_lose = False
skip_question = False

points = 0
point_multiplier = 1
dol_point_multiplier = 1
questions_correct = 0
questions_answered = 0


# The main function that runs every part of the code
def main():
    global skip_question

    sleep_print("Welcome to Spin the Wheel!\n", 2)
    sleep_print("This is a multi-choice trivia game that "
                "tests your knowledge of computer programming in Python!\n", 3)
    sleep_print("To answer, input either 'A', 'B', 'C' or 'D'.\n", 2)
    sleep_print("Each correct question earns you 100 points, "
                "and you can spin a wheel after if so.\n", 2.5)
    sleep_print("Score the most points at the end of 10 turns!\n", 2)

    game_start()
    for i in range(len(questions)):
        if not skip_question:
            print(f"\nQ{i+1}: ", end='')
            question()
        else:
            skip_question = False
            continue
        if i < len(questions) - 1:
            print("\nOnto the next question!"
                  f"\n(You currently have {points} points "
                  f"and a {point_multiplier * dol_point_multiplier}x multiplier.)")
        time.sleep(3)

    print(f"\nCongrats! You have finished the game with {points} points "
          f"and a(n) {questions_correct}/{questions_answered} score!"
          f"\nI hope you enjoyed my game. See you again soon!")


# Asks the user to start the game show
# Returns nothing if yes, else prompts the user again to start
def game_start():
    response = input("Are you ready? (Y): ")

    if response.lower() == "y" or response.lower() == "yes":
        sleep_print("Ok, Let us begin the game!", 2)
        return None
    else:
        print("Say 'Y' or 'Yes' if you wish to begin!")
        return game_start()


# Prompts the user a question, in which they are able to answer for potential rewards
def question():
    global correct_answer
    global questions_answered
    selected_question = -1
    questions_answered += 1

    while selected_question in excluded_indices or selected_question == -1:
        selected_question = random.randint(0, len(questions) - 1)

    sleep_print(f"{questions[selected_question]}", 1.5)

    match selected_question:
        case 0:
            # Q: What is the correct syntax of comments in Python?
            correct_answer = "b"
            print("A: //"
                  "\nB: #"
                  "\nC: /* */"
                  "\nD: A & C")
        case 1:
            # Q: Which one of these keywords is unique to Python?
            correct_answer = "b"
            print("A: switch"
                  "\nB: is"
                  "\nC: while"
                  "\nD: this")
        case 2:
            # Q: Python's syntax is unique for:
            correct_answer = "d"
            print("A: Its variable assignment"
                  "\nB: Its condition statements"
                  "\nC: Its use of curly brackets in loops"
                  "\nD: Its mandatory indentation")
        case 3:
            # Q: Which one of these Python functions is from the time import?
            correct_answer = "a"
            print("A: sleep()"
                  "\nB: find()"
                  "\nC: len()"
                  "\nD: open()")
        case 4:
            # Q: Which of these functions exists for the string objects?
            correct_answer = "a"
            print("A: center()"
                  "\nB: abs()"
                  "\nC: is_integer()"
                  "\nD: pow()")
        case 5:
            # Q: Which keyword is used to exit a loop?
            correct_answer = "c"
            print("A: continue"
                  "\nB: pass"
                  "\nC: break"
                  "\nD: skip")
        case 6:
            # Q: Are the boolean keywords 'true'/'false' case-sensitive when initializing a boolean variable?
            correct_answer = "a"
            print("A: Yes"
                  "\nB: No"
                  "\nC: It does not matter"
                  "\nD: The keywords do not exist")
        case 7:
            # Q: What does 'print("Hello" + "World")' output?
            correct_answer = "d"
            print("A: Hello World"
                  "\nB: \"Hello World\""
                  "\nC: \"HelloWorld\""
                  "\nD: HelloWorld")
        case 8:
            # Q: What function is the ** operator similar to?
            correct_answer = "b"
            print("A: sqrt(n)"
                  "\nB: pow(x, n)"
                  "\nC: power(x, n)"
                  "\nD: exp(x)")
        case 9:
            # Q: What data type does the input() function take?
            correct_answer = "a"
            print("A: String (str)"
                  "\nB: Integer (int)"
                  "\nC: Character (chr)"
                  "\nD: All of the above")

    # Exclude the question that was asked to avoid repeating a previous question
    excluded_indices.append(selected_question)
    get_answer()


# Self-explanatory; gets the answer to a question
def get_answer():
    global questions_correct
    global correct_answer
    global points
    global double_or_lose
    global dol_point_multiplier
    global streak_enabled

    answer = input("\nYour answer: ").lower()

    cur_points = 0

    if answer == correct_answer:
        questions_correct += 1
        sleep_print(f"Correct! (+{100 * point_multiplier * dol_point_multiplier} points)", 2)
        cur_points += 100 * point_multiplier * dol_point_multiplier
        if double_or_lose:
            sleep_print(f"You have a double-or-lose power-up! "
                        f"Doubling your point gain... "
                        f"(+{cur_points * 2} points total)", 1.5)
            cur_points *= 2
            dol_point_multiplier *= 2
        if streak_enabled:
            sleep_print(f"You have a streak power-up! Adding 500 points... "
                        f"(+{cur_points + 500} points total)", 1.5)
            cur_points += 500
        points += cur_points
        spin_the_wheel()
        return None
    elif answer in lettered_answers:
        sleep_print("Incorrect!", 1)
        if double_or_lose:
            sleep_print(f"You lost your double-or-lose power-up! "
                        f"Removing {100 * point_multiplier * dol_point_multiplier} points...", 1.5)
            if points < 100 * point_multiplier * dol_point_multiplier:
                points = 0
            else:
                points -= 100 * point_multiplier * dol_point_multiplier
            double_or_lose = False
            dol_point_multiplier = 1
        if streak_enabled:
            sleep_print(f"You lost your streak power-up! ", 1)
            streak_enabled = False
        sleep_print(f"The correct answer was {correct_answer.upper()}!", 1)
        return None
    else:
        print("Please answer either 'A', 'B', 'C' or 'D'.")
        return get_answer()


# Contains several features:
# ==========================
# One-time guide to the wheel's functionality
# The 'spinning' of the wheel (generating outcome)
# Applying the appropriate effects of the outcome
def spin_the_wheel():
    global wheel_guide_asked

    sleep_print("\nYou are eligible to spin the wheel!", 1.5)

    if not wheel_guide_asked:
        print("Would you like to know more about the wheel? (Y/N)")
        wheel_guide_answer = ""
        while wheel_guide_answer != "y" and wheel_guide_answer != "n":
            wheel_guide_answer = input("> ").lower()
            if wheel_guide_answer == "y":
                wheel_guide()
                wheel_guide_asked = True
            elif wheel_guide_answer == "n":
                wheel_guide_asked = True
            else:
                print("Please answer 'Y' or 'N'.")

    sleep_print_end("\nSpinning the wheel", 0.5, "")
    for i in range(3):
        sleep_print_end(".", (1/3), "")

    print("\n> ", end='')
    wheel_outcome = random.randint(0, 9)

    display_wheel()
    wheel_outcome_manager(wheel_outcome)


# Guide for how the wheel functions
def wheel_guide():
    sleep_print("\nThe wheel is equally divided into 10 different sections.\n", 3)
    sleep_print("Each section may feature point modifiers "
                "such as point & point multiplier gain/loss.\n", 5)
    sleep_print("As well, the wheel offers power-ups that offer different benefits.\n"
                "\nFor instance, one might receive a power-up that permanently "
                "boosts their point gain until they give an incorrect answer.\n", 6.7)
    sleep_print("A wheel will display, after spinning for an outcome. "
                "There are a total of 10 different outcomes.\n", 3)
    sleep_print("With the wheel's function aside, let's spin it!", 1.5)
    return


# Self-explanatory; displays the wheel
def display_wheel():
    spinner = Spinner()
    spinner.start()
    time.sleep(3)
    spinner.stop()
    spinner.join()  # Waits for thread to finish before continuing w/ rest of program


# Determines the outcome of the wheel and applies the appropriate effects
def wheel_outcome_manager(wheel_outcome):
    global points
    global point_multiplier
    global streak_enabled
    global double_or_lose
    global skip_question

    match wheel_outcome:
        case 0:
            sleep_print("+1 to the point multiplier!", 1)
            point_multiplier += 1
        case 1:
            sleep_print("-1 to the point multiplier...", 1)
            if point_multiplier > 1:
                point_multiplier -= 1
            else:
                sleep_print("But nothing happened! Your multiplier can't go below one!", 1)
        case 2:
            sleep_print("Your point multiplier was doubled!", 1)
            point_multiplier *= 2
        case 3:
            sleep_print("Your point multiplier was halved...", 1)
            if point_multiplier > 1:
                point_multiplier //= 2
            else:
                sleep_print("But nothing happened! Your multiplier can't go below one!", 1)
        case 4:
            sleep_print(f"You've gained {50 * point_multiplier * dol_point_multiplier} points!", 1)
            points += 50 * point_multiplier * dol_point_multiplier
        case 5:
            sleep_print(f"You've lost {50 * point_multiplier * dol_point_multiplier} points...", 1)
            if points < 50:
                sleep_print(f"You have less than {50 * point_multiplier * dol_point_multiplier} points though, "
                            f"so you will have 0 points.", 1.5)
                points = 0
            else:
                points -= 50 * point_multiplier * dol_point_multiplier
        case 6:
            if not streak_enabled:
                streak_enabled = True
                sleep_print("Congrats! You now have a streak bonus power-up!"
                      "\nEvery consecutive correct question nets you bonus points!", 2.5)
                sleep_print("If an answer is incorrect, you lose the power-up.", 2)
            else:
                sleep_print("You got a streak bonus, but you already have that...", 1)
                sleep_print(f"Awarded {50 * point_multiplier * dol_point_multiplier} points instead.", 1)
                points += 50 * point_multiplier * dol_point_multiplier
        case 7:
            if not double_or_lose:
                double_or_lose = True
                sleep_print("Congrats! You now have a double-or-lose power-up!", 2)
                sleep_print("The next correct question will double your current point multiplier!"
                            "\nOtherwise, you lose points based on how much you would've gotten on that question.", 3.5)
                sleep_print("(Note that this"
                            " multiplier is independent from the original multiplier, "
                            "but it compounds onto it.)", 2.5)
            else:
                sleep_print(f"You got the double-or-lose power-up, but you already have that, "
                            f"so you'll be given {50 * point_multiplier * dol_point_multiplier} points instead.", 1.5)
                points += 50 * point_multiplier * dol_point_multiplier
        case 8:
            skip_question = True
            sleep_print(f"You're able to skip the next question."
                        f"\nTo compensate, you earn {100 * point_multiplier * dol_point_multiplier} points.", 1.5)
            points += 100 * point_multiplier * dol_point_multiplier
        case 9:
            sleep_print("Nothing happened! Oh well...", 1)


# To ease the use of print and time.sleep() statements
def sleep_print(msg, wait):
    print(msg)
    time.sleep(wait)


# Similar to above, but accounts for if the "\n" end statement should be overridden
def sleep_print_end(msg, wait, end):
    print(msg, end=end)
    time.sleep(wait)


# Run the main() function, which runs most of the code and displays it in the console
main()
