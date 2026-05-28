import requests

# ----------------------------
# CLASS DEFINITIONS
# ----------------------------

class WordleHelper:
    """Main class to handle Wordle logic."""

    WORD_LIST_URL = "https://raw.githubusercontent.com/dwyl/english-words/master/words.txt"

    def __init__(self):
        self.word_list = []
        self.filtered_words = []

    def download_word_list(self):
        """Download and filter a list of 5-letter words."""
        print("Downloading word list...")
        response = requests.get(self.WORD_LIST_URL)
        response.raise_for_status()
        words = response.text.splitlines()
        self.word_list = [word.lower() for word in words if len(word) == 5 and word.isalpha()]
        self.filtered_words = self.word_list.copy()  # Initialize filtered_words with the full word list
        print(f"Total 5-letter words: {len(self.word_list)}")

    def filter_words(self, guess, feedback):
        """
        Filter words based on the previous guess and feedback.
        Feedback uses:
        - 'g' for green (correct letter, correct position)
        - 'y' for yellow (correct letter, wrong position)
        - 'b' for black/gray (letter not in the word)
        """
        new_filtered_words = []
        for word in self.filtered_words:
            valid = True
            for i, (letter, fb) in enumerate(zip(guess, feedback)):
                if fb == 'g':  # Green: must match at this position
                    if word[i] != letter:
                        valid = False
                        break
                elif fb == 'y':  # Yellow: must be in the word, but not at this position
                    if letter not in word or word[i] == letter:
                        valid = False
                        break
                elif fb == 'b':  # Black: must not be in the word
                    # If the letter is black but appears in a green/yellow position, it's valid
                    if letter in word and letter not in [guess[j] for j, f in enumerate(feedback) if f in ('g', 'y')]:
                        valid = False
                        break
            if valid:
                new_filtered_words.append(word)
        self.filtered_words = new_filtered_words
        print(f"Possible words remaining: {self.filtered_words}")

    def recommend_next_guess(self):
        """
        Recommend the next best guess.
        For simplicity, just return the first word in the filtered list.
        """
        if self.filtered_words:
            return self.filtered_words[0]
        else:
            return None


class WordleGame:
    """Class to handle user interaction and game flow."""

    def __init__(self):
        self.helper = WordleHelper()

    def start(self):
        """Start the Wordle helper program."""
        # Step 1: Download the word list
        self.helper.download_word_list()

        # Step 2: Main game loop
        while True:
            # Input the previous guess and feedback
            previous_guess = input("Enter your previous guess (or type 'exit' to quit): ").lower()
            if previous_guess == 'exit':
                print("Goodbye!")
                break

            feedback = input("Enter feedback (g=green, y=yellow, b=black): ").lower()

            # Validate inputs
            if len(previous_guess) != 5 or len(feedback) != 5:
                print("Error: Both guess and feedback must be 5 characters long.")
                continue
            if not all(fb in 'gyb' for fb in feedback):
                print("Error: Feedback must only contain 'g', 'y', or 'b'.")
                continue

            # Step 3: Filter the word list
            self.helper.filter_words(previous_guess, feedback)

            # Step 4: Recommend the next guess
            next_guess = self.helper.recommend_next_guess()
            if next_guess:
                print(f"Recommended next guess: {next_guess}")
                #print(WordleHelper.filtered_words())
            else:
                print("No valid words found. Check your inputs!")
                break


# ----------------------------
# MAIN PROGRAM
# ----------------------------

if __name__ == "__main__":
    game = WordleGame()
    game.start()
