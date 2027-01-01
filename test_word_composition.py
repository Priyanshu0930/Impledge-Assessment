import io
import contextlib
import os
import subprocess
import sys
import tempfile
import unittest

import word_composition as wc

HERE = os.path.dirname(os.path.abspath(__file__))


def load_words(filename):
    #Loads the sample input file into a set, same way analyse_file does
    with open(filename, encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


class IsCompoundTests(unittest.TestCase):
    def setUp(self):
        self.words = load_words(os.path.join(HERE, "Input_01.txt"))

    def test_longest_compound_is_detected(self):
        self.assertTrue(wc.is_compound("ratcatdogcat", self.words))

    def test_second_compound_is_detected(self):
        self.assertTrue(wc.is_compound("catsdogcats", self.words))

    def test_plain_words_are_not_compound(self):
        for word in ("cat", "cats", "dog", "rat"):
            with self.subTest(word=word):
                self.assertFalse(wc.is_compound(word, self.words))

    def test_word_without_smaller_parts_is_not_compound(self):
        self.assertFalse(wc.is_compound("hippopotamuses", self.words))

    def test_word_with_unmatched_letter_is_not_compound(self):
        self.assertFalse(wc.is_compound("catxdogcatsrat", self.words))

    def test_word_equal_to_two_copies_of_a_part(self):
        self.assertTrue(wc.is_compound("dogdog", {"dog"}))

    def test_word_equal_to_itself_only(self):
        #A word matching itself as a single piece must not count as compound
        self.assertFalse(wc.is_compound("dog", {"dog"}))

    def test_empty_word(self):
        self.assertFalse(wc.is_compound("", self.words))


class AnalyseFileTests(unittest.TestCase):
    def test_sample_input_returns_top_two_compounds(self):
        results, elapsed = wc.analyse_file(os.path.join(HERE, "Input_01.txt"))
        self.assertEqual(results, ["ratcatdogcat", "catsdogcats"])
        self.assertGreaterEqual(elapsed, 0)

    def test_file_without_compound_words(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write("cat\ndog\nrat\n")
            path = f.name
        try:
            results, _ = wc.analyse_file(path)
            self.assertEqual(results, [])
        finally:
            os.remove(path)

    def test_duplicate_and_blank_lines_are_ignored(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write("cat\ndog\ncatdog\n\ncatdog\n\n")
            path = f.name
        try:
            results, _ = wc.analyse_file(path)
            self.assertEqual(results, ["catdog"])
        finally:
            os.remove(path)

    def test_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            wc.analyse_file("does_not_exist.txt")


class ProcessFilesTests(unittest.TestCase):
    def setUp(self):
        self.input_path = os.path.join(HERE, "Input_01.txt")

    def test_results_are_written_to_output_file(self):
        with tempfile.TemporaryDirectory() as folder:
            output_file = os.path.join(folder, "Output.txt")
            wc.process_files([self.input_path], output_file=output_file)
            with open(output_file, encoding="utf-8") as f:
                content = f.read()
        self.assertIn("File:", content)
        self.assertIn("Longest compound: ratcatdogcat", content)
        self.assertIn("2nd longest: catsdogcats", content)
        self.assertIn("Time taken:", content)

    def test_missing_file_is_reported_without_crashing(self):
        with tempfile.TemporaryDirectory() as folder:
            output_file = os.path.join(folder, "Output.txt")
            wc.process_files(["does_not_exist.txt"], output_file=output_file)
            with open(output_file, encoding="utf-8") as f:
                content = f.read()
        self.assertIn("does_not_exist.txt -> Not found", content)


class CliTests(unittest.TestCase):
    def run_main(self, argv):
        #Runs main() with the given arguments and captures what it prints
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            wc.main(argv)
        return buffer.getvalue()

    def test_choice_can_be_passed_as_cli_argument(self):
        output = self.run_main(["3", "1"])
        self.assertIn("Longest compound: ratcatdogcat", output)
        self.assertIn("2nd longest: catsdogcats", output)

    def test_non_numeric_start_number_does_not_crash(self):
        output = self.run_main(["1", "abc", "2"])
        self.assertIn("not a valid number", output)

    def test_non_numeric_end_number_does_not_crash(self):
        output = self.run_main(["1", "1", "xyz"])
        self.assertIn("not a valid number", output)

    def test_start_greater_than_end_is_rejected(self):
        output = self.run_main(["1", "5", "2"])
        self.assertIn("must not be greater than", output)

    def test_non_numeric_file_number_does_not_crash(self):
        output = self.run_main(["3", "abc"])
        self.assertIn("not a valid file number", output)

    def test_invalid_choice_is_rejected(self):
        output = self.run_main(["9"])
        self.assertIn("Invalid choice", output)

    def test_single_file_runs_from_command_line(self):
        result = subprocess.run(
            [sys.executable, os.path.join(HERE, "word_composition.py"), "3", "1"],
            capture_output=True,
            text=True,
            cwd=HERE,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Longest compound: ratcatdogcat", result.stdout)


if __name__ == "__main__":
    unittest.main()
