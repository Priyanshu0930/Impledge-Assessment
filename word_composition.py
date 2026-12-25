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
            out.write("\n".join(lines)) #Creates and save result in Output.txt
        print("Results saved to Output.txt")
    else:
        print("\n" + "\n".join(lines)) #Output for 3rd option to print in terminal

def main():
    print("\nChoose an option:")
    print("1. Analyse range of files")
    print("2. Analyse all Input files")
    print("3. Analyse a single file")
    choice = input("\nEnter one of the above choice: ").strip()
    if choice == "1":
        start_int = int(input("Start file number: ").strip())
        end_int = int(input("End file number: ").strip())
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
        num = input("Enter file number: ").strip()
        filename = f"Input_{num.zfill(2)}.txt"  
        if not os.path.exists(filename):
            print(f"File '{filename}' not found.")
            return
        process_files([filename])   
    else:
        print("Invalid choice. Please enter 1, 2 or 3.")

if __name__ == "__main__":
    main()