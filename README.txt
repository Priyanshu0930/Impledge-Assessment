Word Composition Problem
Contributor: Priyanshu Yadav

GOAL
	Reads a word list from a file and finds the two longest words that are made up of smaller words from the same list.

INPUT
	Text file with one word per line, all lowercase. Example: Input_01.txt, Input_02.txt

FUNCTIONS
	1. is_compound(word, words) - Checks if a word can be formed by joining 2 or more smaller words from the list. Uses a DP array where dp[i] stores how many pieces cover word[:i]. Returns true only if the full word needs at least 2 pieces.
	2. analyse_file(filename) - Opens the file, loads all words into a set, finds top 2 compound words and returns them with time taken.
	3. process_files(files, output_file) - Runs analyse_file on each given file and either prints results to terminal or saves to Output.txt.
	4. main(argv) - Shows menu to user, takes input (from the command line or interactively) and calls process_files accordingly.

APPROACH
	1. Store all words in a set for O(1) lookup
	2. Sort words longest first so we stop early after finding top 2
	3. For each word run a DP check - try every possible split and count valid pieces
	4. A word is compound only if it needs at least 2 pieces to be formed

HOW TO RUN
	Requires Python 3. No external libraries are needed; the script only uses the built-in modules time, os and sys.
	Run from the folder that contains the Input_XX.txt files.

	Interactive mode:
		python word_composition.py
	On running, choose from 3 options:
	1. Analyse a range of files (enter start and end file number, saves results to Output.txt)
	2. Analyse all Input files in folder (scans folder automatically, saves results to Output.txt)
	3. Analyse a single file (enter file number, shows result in terminal)

	Command line mode (choice and further inputs can be passed as arguments):
		python word_composition.py 3 1		Analyses Input_01.txt and prints results in the terminal
		python word_composition.py 3 2		Analyses Input_02.txt and prints results in the terminal
		python word_composition.py 1 1 2		Analyses Input_01.txt and Input_02.txt, saves results to Output.txt
		python word_composition.py 2		Analyses all Input_XX.txt files, saves results to Output.txt

	Invalid input (wrong choice number, non-numeric file numbers) is reported with a message instead of crashing.

HOW TO RUN THE TESTS
	Unit tests are in test_word_composition.py. They cover is_compound (positive cases, negative cases, edge cases), analyse_file (sample input, duplicates/blank lines, missing file) and the command line behaviour (arguments and non-numeric input).

	Run all tests (from this folder):
		python -m unittest test_word_composition -v
	Runs on both Input_01.txt and temporary files, so it does not need Input_02.txt.

	Alternative commands that also work:
		python -m unittest discover -s . -p "test_*.py"
		python test_word_composition.py

SAMPLE OUTPUT FORMAT FOR EACH FILE ANALYSIS INDEPENDENTLY
	File: Input_01.txt
	Longest compound: ratcatdogcat
	2nd longest: catsdogcats
	Time taken: 0.38 ms

	File: Input_02.txt
	Longest compound: ethylenediaminetetraacetates
	2nd longest: electroencephalographically
	Time taken: 447.07 ms
