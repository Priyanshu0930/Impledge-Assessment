import sys
import time
import os

def is_compound(word, words):
    n = len(word)
    dp = [-1] * (n + 1) #-1 means this position is not reachable yet
    dp[0] = 0 #Starts with 0 pieces used
    for i in range(n):
        if dp[i] == -1: #Skips if the position isn't reachable
            continue
        for j in range(i + 1, n + 1):
            if word[i:j] in words: #Check if slice is a valid word
                dp[j] = max(dp[j], dp[i] + 1) #Updates piece count at position j
    return dp[n] >= 2 #Valid only if formed by 2 or more words

def analyse_file(filename):
    start = time.perf_counter() #Starts timer
    with open(filename, encoding="utf-8") as f:
        words = set()
        for line in f:
            word = line.strip() #Removes whitespace and newline
            if word:
                words.add(word) #Set ignores duplicates automatically
    results = []
    for word in sorted(words, key=lambda x: (-len(x), x)): #Checks longer words first so to stop early
        if is_compound(word, words):
            results.append(word)
        if len(results) == 2: #Stops on finding top 2 words
            break
    elapsed = (time.perf_counter() - start) * 1000 #Converts to milliseconds
    return results, elapsed

def process_files(files, output_file=None):
    lines = []
    for filename in files:
        try:
            results, elapsed = analyse_file(filename)
            lines.append(f"File: {filename}")
            if results:
                lines.append(f"Longest compound: {results[0]}") #Longest compound word
            else:
                lines.append("Longest compound: Not found")
            if len(results) > 1:
                lines.append(f"2nd longest: {results[1]}") #Second longest compound word
            else:
                lines.append("2nd longest: Not found")
            lines.append(f"Time taken: {elapsed:.2f} ms")
            lines.append("")
        except FileNotFoundError:
            lines.append(f"File: {filename} -> Not found")
            lines.append("")
    if output_file:
        with open(output_file, "w", encoding="utf-8") as out:
            out.write("\n".join(lines)) #Creates and saves results in the output file
        print(f"Results saved to {output_file}")
    else:
        print("\n" + "\n".join(lines)) #Output for 3rd option to print in terminal

def _read_int(prompt, args):
    #Takes the next CLI argument if present, otherwise asks the user
    if args:
        value = args.pop(0)
    else:
        value = input(prompt)
    value = value.strip()
    try:
        return int(value)
    except ValueError:
        print(f"'{value}' is not a valid number. Please enter a whole number.")
        return None

def _single_file_name(num):
    #Builds candidate file names for a given file number (e.g. 2 -> Input_2.txt or Input_02.txt)
    candidates = [f"Input_{num}.txt", f"Input_{int(num):02d}.txt"]
    for name in candidates:
        if os.path.exists(name):
            return name
    return None

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv) #Extra CLI arguments after the choice
    print("\nChoose an option:")
    print("1. Analyse range of files")
    print("2. Analyse all Input files")
    print("3. Analyse a single file")
    if args:
        choice = args.pop(0).strip() #Choice can also come from the CLI, e.g. python word_composition.py 3
    else:
        choice = input("\nEnter one of the above choice: ").strip()
    if choice == "1":
        start_int = _read_int("Start file number: ", args)
        if start_int is None: #Non-numeric input, message already shown
            return
        end_int = _read_int("End file number: ", args)
        if end_int is None: #Non-numeric input, message already shown
            return
        if start_int > end_int:
            print("Start file number must not be greater than end file number.")
            return
        all_files = sorted([
            f for f in os.listdir(".")
            if f.startswith("Input_") and f.endswith(".txt")])
        files_in_range = []
        for f in all_files:
            num_part = f[6:-4].lstrip("0") or "0"
            if num_part.isdigit() and start_int <= int(num_part) <= end_int:
                files_in_range.append(f)
        if not files_in_range:
            print("No Input file found.")
            return
        process_files(files_in_range, output_file="Output.txt")
    elif choice == "2":
        files = sorted([
            f for f in os.listdir(".")
            if f.startswith("Input_") and f.endswith(".txt")])
        if not files:
            print("No Input files found in this folder.")
            return
        process_files(files, output_file="Output.txt")
    elif choice == "3":
        if args:
            num = args.pop(0).strip()
        else:
            num = input("Enter file number: ").strip()
        if not num.isdigit():
            print(f"'{num}' is not a valid file number. Please enter a whole number.")
            return
        filename = _single_file_name(num)
        if filename is None:
            print(f"File 'Input_{num}.txt' not found.")
            return
        process_files([filename])
    else:
        print("Invalid choice. Please enter 1, 2 or 3.")

if __name__ == "__main__":
    main()
