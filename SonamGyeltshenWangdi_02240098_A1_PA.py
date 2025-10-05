# Function 1: Perfect Number Sum Calculator
def perfect_number_sum(start, end):
    """Finds the sum of all perfect numbers between start and end."""
    def is_perfect(num):
        total = 0
        for i in range(1, num):
            if num % i == 0:
                total += i
        return total == num

    sum_of_perfect = 0
    for n in range(start, end + 1):
        if is_perfect(n):
            sum_of_perfect += n
    return sum_of_perfect


# Function 2: Weight Unit Converter
def weight_converter(value, direction):
    """Converts weight between kilograms and pounds."""
    if direction.upper() == "K":
        # Convert kilograms to pounds
        return round(value * 2.205, 2)
    elif direction.upper() == "P":
        # Convert pounds to kilograms
        return round(value / 2.205, 2)
    else:
        return None


# Function 3: Vowel Counter
def vowel_counter(text):
    """Counts the number of vowels in a string."""
    vowels = "aeiouAEIOU"
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


# Function 4: Average and Range Finder
def average_and_range(numbers):
    """Finds the average and range of a list of numbers."""
    average = sum(numbers) / len(numbers)
    number_range = max(numbers) - min(numbers)
    return average, number_range


# Function 5: String Reverser with Word Count
def string_reverser_with_word_count(text):
    """Reverses the string and counts the number of words."""
    reversed_text = text[::-1]
    word_list = text.split()
    word_count = len(word_list)
    return reversed_text, word_count


# Function 6: Specific Word Counter (from local file)
def specific_word_counter(filename):
    """Counts how many times 'is', 'are', 'has', and 'have' appear in a text file."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().lower()
        words_to_check = ["is", "are", "has", "have"]
        word_counts = {}
        for word in words_to_check:
            word_counts[word] = content.split().count(word)
        return word_counts
    except FileNotFoundError:
        print("File not found. Please make sure the file name is correct.")
        return None


# ---------------- MAIN PROGRAM ----------------
def main():
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Perfect Number Sum Calculator")
        print("2. Weight Unit Converter")
        print("3. Vowel Counter")
        print("4. Average and Range Finder")
        print("5. String Reverser with Word Count")
        print("6. Specific Word Counter (from file)")
        print("0. Exit")

        choice = input("Enter your choice (0-6): ")

        if choice == "1":
            try:
                start = int(input("Enter start of range: "))
                end = int(input("Enter end of range: "))
                result = perfect_number_sum(start, end)
                print("Sum of perfect numbers:", result)
            except ValueError:
                print("Please enter valid numbers!")

        elif choice == "2":
            try:
                value = float(input("Enter weight value: "))
                direction = input("Enter 'K' for Kg to Pounds or 'P' for Pounds to Kg: ")
                result = weight_converter(value, direction)
                if result is not None:
                    print("Converted value:", result)
                else:
                    print("Invalid option entered.")
            except ValueError:
                print("Please enter a number for weight.")

        elif choice == "3":
            text = input("Enter a text: ")
            print("Total vowels:", vowel_counter(text))

        elif choice == "4":
            try:
                n = int(input("How many numbers do you want to enter? "))
                nums = []
                for i in range(n):
                    num = float(input(f"Enter number {i + 1}: "))
                    nums.append(num)
                avg, rng = average_and_range(nums)
                print(f"Average = {avg}, Range = {rng}")
            except ValueError:
                print("Please enter valid numeric values.")

        elif choice == "5":
            text = input("Enter a sentence: ")
            reversed_text, word_count = string_reverser_with_word_count(text)
            print("Reversed text:", reversed_text)
            print("Word count:", word_count)

        elif choice == "6":
            filename = input("Enter the file name (example: sample.txt): ")
            counts = specific_word_counter(filename)
            if counts:
                for word, count in counts.items():
                    print(f"{word}: {count}")

        elif choice == "0":
            print("Thank you! Exiting the program.")
            break

        else:
            print("Invalid choice. Please enter a number between 0 and 6.")


# Run the main program
if __name__ == "__main__":
    main()