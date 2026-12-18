"""Guess a number between 1 and 10.

Shows a for loop, conditions, break, and a flag that records the result.
"""

secret = 7
max_attempts = 5
won = False

# range(1, 6) gives 1, 2, 3, 4, 5 -- the end value is excluded.
for attempt in range(1, max_attempts + 1):
    # input() always returns text, so we convert it to an integer.
    # Typing letters here raises ValueError; that is expected for now.
    guess = int(input("Attempt " + str(attempt) + ": "))

    if guess == secret:
        won = True
        break  # leave the loop immediately -- no more attempts needed

    if guess < secret:
        print("Too low")
    else:
        print("Too high")

# This runs after the loop, whether it ended by break or by exhausting attempts.
if won:
    print("Correct on attempt", attempt)
else:
    print("Out of attempts. The number was", secret)

# Ideas to test:
#   - Change max_attempts to 2.
#   - Change the secret to a different number.
#   - Add a hint after two wrong guesses.
