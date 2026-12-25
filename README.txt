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
	4. main() - Shows menu to user, takes input and calls process_files accordingly.

APPROACH
	1. Store all words in a set for O(1) lookup
	2. Sort words longest first so we stop early after finding top 2
	3. For each word run a DP check - try every possible split and count valid pieces
	4. A word is compound only if it needs at least 2 pieces to be formed

HOW TO RUN
Import Libraries viz time(to check how long program takes to process) and os(to scan and check if the stated fle exists or not)
Command to import library: import time
			   			   import os
Name of Main file to run: word_composition.py
Command to run in Terminal: 'python word_composition.py' (Then enter value of choice number you wish to scan) else try 'python word_composition.py x'(where 'x' refers to choice number based on given options to proceed further.)
	On running, choose from 3 options:
	1. Analyse a range of files(Enter start and end file number, saves results to Output.txt)
	2. Analyse all Input files in folder(Scans folder automatically, saves results to Output.txt)
	3. Analyse a single file(Enter file number, shows result in terminal)

SAMPLE OUTPUT FORMAT FOR EACH FILE ANALYSIS INDEPENDENTLY
	File: Input_01.txt
	Longest compound: ratcatdogcat
	2nd longest: catsdogcats
	Time taken: 0.38 ms
