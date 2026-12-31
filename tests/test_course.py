import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
BASH = os.environ.get("BASH_UNDER_TEST") or shutil.which("bash")


class CourseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not BASH:
            raise RuntimeError("Bash is required; set BASH_UNDER_TEST")
        version = subprocess.run(
            [BASH, "-c", 'printf "%s.%s" "${BASH_VERSINFO[0]}" "${BASH_VERSINFO[1]}"'],
            capture_output=True, text=True, check=True,
        ).stdout
        if tuple(map(int, version.split("."))) < (5, 3):
            raise RuntimeError(
                f"Bash 5.3+ is required, found {version}; set BASH_UNDER_TEST"
            )

    def script(self, chapter, lesson, name):
        matches = list(ROOT.glob(f"C{chapter:02}_*/{lesson}*/{name}"))
        self.assertEqual(len(matches), 1, matches)
        return matches[0]

    def run_script(self, chapter, lesson, name, *args, cwd=None, input=None, env=None):
        return subprocess.run(
            [BASH, str(self.script(chapter, lesson, name)), *map(str, args)],
            cwd=cwd or ROOT, input=input, capture_output=True, text=True,
            timeout=10, env={**os.environ, "LC_ALL": "C", **(env or {})},
        )

    def assert_success(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        return result.stdout

    def test_all_bash_syntax(self):
        scripts = [
            path for directory in [*ROOT.glob("C[0-9][0-9]_*"), ROOT / "lib"]
            for path in directory.rglob("*")
            if path.is_file() and re.match(rb"#![^\n]*bash", path.read_bytes())
        ]
        self.assertGreater(len(scripts), 90)
        for path in scripts:
            with self.subTest(script=path.relative_to(ROOT)):
                result = subprocess.run(
                    [BASH, "-O", "extglob", "-n", str(path)],
                    capture_output=True, text=True, timeout=5,
                    env={**os.environ, "LC_ALL": "C"},
                )
                if path.name == "06_00_01-syntax-error":
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("syntax error", result.stderr.lower())
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)

    def test_readme_links_and_index(self):
        text = (ROOT / "README.md").read_text()
        headings = re.findall(r"^#{1,6} (.+)$", text, re.MULTILINE)
        anchors = {
            re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
            for heading in headings
        }
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if target.startswith("https://"):
                continue
            with self.subTest(target=target):
                if target.startswith("#"):
                    self.assertIn(target[1:], anchors)
                else:
                    path = ROOT / unquote(target)
                    self.assertTrue(path.exists(), target)
                    if path.is_dir():
                        self.assertTrue(
                            any(item.is_file() for item in path.rglob("*")),
                            f"Empty directory will not survive a clone: {target}",
                        )
        for number in range(1, 18):
            self.assertTrue(any(h.startswith(f"Chapter {number:02}:") for h in headings))
        for chapter in ROOT.glob("C[0-9][0-9]_*"):
            for lesson in chapter.iterdir():
                if lesson.is_dir() and any(p.is_file() for p in lesson.rglob("*")):
                    self.assertIn(f"./{lesson.relative_to(ROOT)}/", text)
        self.assertEqual(list(ROOT.glob("C*/**/*.md")), [])
        self.assertEqual(text.count("```") % 2, 0)

    def test_readme_bash_blocks_parse(self):
        text = (ROOT / "README.md").read_text()
        for block in re.findall(r"```bash\n(.*?)```", text, re.DOTALL):
            with self.subTest(block=block[:60]):
                result = subprocess.run(
                    [BASH, "-O", "extglob", "-n"], input=block,
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_input_preserves_whitespace_and_backslashes(self):
        for name in ("foo", "hello"):
            result = self.run_script(3, "03_01", name, input="  Ada\\Lovelace  \n")
            self.assertEqual(self.assert_success(result), "hello   Ada\\Lovelace  \n")
            result = self.run_script(3, "03_01", name, input="")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Could not read", result.stderr)

    def test_unterminated_read_comparison(self):
        output = self.assert_success(self.run_script(3, "03_04", "03_04_01-read-input"))
        self.assertEqual(output.count("we read line hello"), 1)
        self.assertIn("Second loop", output)

    def test_case_preserves_names(self):
        output = self.assert_success(self.run_script(
            4, "04_00", "04_00_00-case", "dave eddy", "emma stone", "Ada Lovelace"
        ))
        self.assertEqual(output.splitlines(), [
            "hello dave eddy!", "hello emma stone!", "goodbye mister Ada Lovelace"
        ])

    def test_case_terminators(self):
        for name, expected in (
            ("04_00_02-simple", ["matched d*"]),
            ("04_00_03-always-fallthrough",
             ["matched d*", "matched dave", "matched f*", "matched foo", "matched anything"]),
            ("04_00_04-try-agaian", ["matched d*", "matched dave", "matched anything"]),
        ):
            with self.subTest(name=name):
                output = self.assert_success(self.run_script(4, "04_00", name))
                self.assertEqual(output.splitlines(), expected)

    def test_array_elements_and_copy(self):
        output = self.assert_success(self.run_script(4, "04_01", "04_01_02-indexed-arrays-elements"))
        self.assertIn("item is: <hi there friendo>", output)
        self.assertIn("Number of elements: 4", output)
        self.assertIn("item is: <there>", output)

    def test_command_substitution_context(self):
        output = self.assert_success(self.run_script(4, "04_04", "04_04_00-mini_program"))
        self.assertIn("i is 5", output)
        self.assertIn("i is 6", output)
        self.assertIn("i is now 6", output)
        self.assertEqual(output.count("thing is hi"), 2)

    def test_arithmetic_behavior_and_validation(self):
        for number, parity in (("08", "even"), ("9", "odd"), ("0", "even")):
            output = self.assert_success(self.run_script(
                4, "04_05", "04_05_01-arithmetic-gotchas", number
            ))
            self.assertIn(f"the number is {parity}", output)
            self.assertIn("2+2 status: 0; 2-2 status: 1", output)
            self.assertIn("Post-increment subshell status: 1", output)
            self.assertNotIn("This line is not reached", output)
            self.assertIn("i is 3", output)
        for number in ("hello", "-1", "1234567890"):
            result = self.run_script(4, "04_05", "04_05_01-arithmetic-gotchas", number)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Supply a non-negative integer", result.stderr)

    def test_process_substitution_counters(self):
        with tempfile.TemporaryDirectory(prefix="bash course ") as directory:
            data = Path(directory) / "words"
            data.write_text("dave\ndelta\nother")
            output = self.assert_success(self.run_script(
                4, "04_06", "04_06_00-process-substitution", data
            ))
            self.assertIn("found 0 words", output)
            self.assertIn("found 2 words", output)
            output = self.assert_success(self.run_script(
                4, "04_06", "04_06_01-process-substitution-here-string", data
            ))
            self.assertIn("found 2 words", output)
            result = self.run_script(4, "04_06", "04_06_00-process-substitution", data / "missing")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Cannot read dictionary", result.stderr)

    def test_recap_errors_and_unique_values(self):
        output = self.assert_success(self.run_script(
            4, "04_07", "04_07_01-chapter-recap", "associative", "a b", "a b", "c"
        ))
        self.assertIn("found: 2 unique arguments", output)
        for args in ((), ("associative", ""), ("commands", "printf")):
            result = self.run_script(4, "04_07", "04_07_01-chapter-recap", *args)
            self.assertNotEqual(result.returncode, 0)
            self.assertTrue(result.stderr)
        self.assert_success(self.run_script(4, "04_07", "04_07_01-chapter-recap", "commands", "uname"))

    def test_text_processing_examples(self):
        for lesson, name, expected in (
            ("05_00", "05_00_cut_and_tr", "Alice,New York"),
            ("05_01", "05_01_sed_awk_and_grep", "Alice is 30 years old"),
            ("05_02", "05_02_find_command", "Found file:"),
        ):
            output = self.assert_success(self.run_script(5, lesson, name))
            self.assertIn(expected, output)
        with tempfile.TemporaryDirectory(prefix="bash course ") as directory:
            (Path(directory) / "a b\nc.csv").write_text("name,age\nAda,30\n")
            output = self.assert_success(self.run_script(
                5, "05_02", "05_02_find_command", directory
            ))
            self.assertIn("a b\nc.csv", output)

    def test_intentional_failure_lessons_remain_observable(self):
        path = self.script(6, "06_00", "06_00_02-undefined")
        output = self.assert_success(self.run_script(6, "06_00", path.name))
        self.assertIn("baz is \n", output)
        strict = subprocess.run(
            [BASH, "-u", str(path)], capture_output=True, text=True, timeout=5,
            env={**os.environ, "LC_ALL": "C"},
        )
        self.assertNotEqual(strict.returncode, 0)
        self.assertIn("unbound variable", strict.stderr)
        for chapter, lesson, name in (
            (4, "04_05", "04_05_02-arithmetic-base"),
            (11, "11_00", "11_00_01-printf-integers"),
        ):
            result = self.run_script(chapter, lesson, name)
            self.assertTrue(result.stderr, name)
        for name, status in (("13_00_02-trap-exit", 1), ("13_00_03-exit-override", 2)):
            result = self.run_script(13, "13_00", name)
            self.assertEqual(result.returncode, status)
            self.assertIn("cleanup function running", result.stdout)

    def test_function_output_status_and_regex_captures(self):
        output = self.assert_success(self.run_script(7, "07_02", "07_02_02-return-codes"))
        self.assertIn("function call output=YSAP, function call exit code=44", output)
        output = self.assert_success(self.run_script(
            11, "11_02", "11_02_03-simple-with-comments"
        ))
        self.assertEqual(output.splitlines(), ["match", "dave", "d", "dave", "d"])

    def test_sourcing_from_another_directory(self):
        with tempfile.TemporaryDirectory(prefix="bash course ") as directory:
            for name in ("07_00_00-say-bye", "07_00_01-say-hi",
                         "07_00_02-say-hi-sourcing-logic", "07_00_03-say-hi-sourcing-parameter"):
                output = self.assert_success(self.run_script(7, "07_00", name, cwd=directory))
                self.assertIn("dave", output)
                self.assertIn("buddy", output)
            output = self.assert_success(self.run_script(
                7, "07_01", "07_01_00-curly-vs-parens", cwd=directory
            ))
            self.assertIn("after subshell name = buddy", output)
            self.assertIn("after name = dave", output)

    def test_replacement_and_array_slice(self):
        output = self.assert_success(self.run_script(8, "08_00", "08_00_00-intro-param-expansion"))
        self.assertIn('Capitalizing characters matching [na]', output)
        self.assertIn("trAiAN.merfu", output)
        output = self.assert_success(self.run_script(8, "08_00", "08_00_02-alternative-for-tr", "/a/e"))
        self.assertIn("/_a_/_e_", output)
        self.assertIn("/_&_/_&_", output)
        self.assertIn("/a\n", output)
        self.assertIn("e\n", output)
        output = self.assert_success(self.run_script(8, "08_01", "08_01_00-printf-intro"))
        self.assertIn('${arr[@]:n:k}', output)
        self.assertIn("charlie\ndelta\necho\nfoxtrot\n", output)

    def test_extended_glob_paths_with_spaces(self):
        with tempfile.TemporaryDirectory(prefix="bash course ") as directory:
            for name in ("foo.txt", "barbar.txt", "foo.jpg"):
                (Path(directory) / name).touch()
            output = self.assert_success(self.run_script(
                9, "09_01", "09_01_00-extended-globbing", directory
            ))
            self.assertIn(str(Path(directory) / "foo.jpg"), output)
            self.assertIn(str(Path(directory) / "barbar.txt"), output)

    def test_glob_options(self):
        output = self.assert_success(self.run_script(9, "09_02", "09_02_00-glob-options"))
        self.assertIn("nullglob: 0 visible matches", output)
        self.assertIn("dotglob: 1 matches including hidden files", output)
        self.assertIn(".hidden-file", output)
        self.assertIn("globstar: recursive entries", output)

    def test_brace_generation(self):
        output = self.assert_success(self.run_script(10, "10_00", "10_00_00-brace_expansion_intro"))
        self.assertIn("hello world foo bar baz", output)
        self.assertIn("{hello, foo, bar, baz}", output)
        output = self.assert_success(self.run_script(10, "10_01", "10_01_00-braces_and_globing"))
        self.assertIn("*.mov>", output)

    def test_mapfile_matches_robust_read_loop(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "data.txt").write_text("  hello  \nback\\slash\nlast")
            read = self.run_script(11, "11_03", "11_03_00-while-read", cwd=directory)
            mapped = self.run_script(11, "11_03", "11_03_02-mapfile-trim", cwd=directory)
            self.assertEqual(self.assert_success(read), self.assert_success(mapped))
            self.assertEqual(read.stdout, "<  hello  >\n<back\\slash>\n<last>\n")

    def test_fifo_all_in_one_and_cleanup(self):
        with tempfile.TemporaryDirectory(prefix="bash course ") as directory:
            output = self.assert_success(self.run_script(
                13, "13_01", "13_01_03-all-in-one", cwd=directory,
                env={"TMPDIR": directory},
            ))
            self.assertEqual(sorted(output.splitlines()), [
                "[read line] [client bar] hello",
                "[read line] [client baz] hello",
                "[read line] [client foo] hello",
            ])
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_fifo_examples_reject_regular_files(self):
        with tempfile.TemporaryDirectory() as directory:
            pipe = Path(directory) / "new_pipe"
            pipe.write_text("do not overwrite")
            for name, args in (
                ("13_01_00-basic-reader", (pipe,)),
                ("13_01_01-forever-read", (pipe,)),
                ("13_01_02-client-writer", ("Dave", pipe)),
            ):
                result = self.run_script(13, "13_01", name, *args)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Not a FIFO", result.stderr)
            self.assertEqual(pipe.read_text(), "do not overwrite")

    def test_piped_terminal_output_has_no_escape_codes(self):
        for name in ("14_02_00-check-terminal", "14_02_00-check-terminal-with-colours",
                     "14_02_01-check-terminal-alternative"):
            output = self.assert_success(self.run_script(14, "14_02", name))
            self.assertNotIn("\x1b", output)

    def test_printf_alignment_and_numeric_reference(self):
        output = self.assert_success(self.run_script(11, "11_00", "11_00_00-printf-string"))
        self.assertIn("printf with right-justified padding\n     hello      world", output)
        self.assertIn("printf with left-justified padding\na          b", output)
        output = self.assert_success(self.run_script(14, "14_00", "to_be_indexed"))
        self.assertIn("8\n255\nff\n", output)
        self.assertIn("\x1b[1mBold\x1b[0m", output)

    def test_good_filename_iteration_and_empty_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            files = Path(directory) / "files"
            files.mkdir()
            result = self.run_script(16, "16_00", "16_00_01-good", cwd=directory)
            self.assertEqual(self.assert_success(result), "")
            (files / "a b").touch()
            (files / "c\nd").touch()
            output = self.assert_success(self.run_script(16, "16_00", "16_00_01-good", cwd=directory))
            self.assertEqual(output.count("file is "), 2)
            self.assertIn("./files/a b", output)
            self.assertIn("./files/c\nd", output)

    def test_alias_function_preserves_argument(self):
        output = self.assert_success(self.run_script(
            16, "16_01", "16_01_00-aliases-gotchas", "Ada Lovelace"
        ))
        self.assertEqual(output, "hello Ada Lovelace nice to meet you\n")

    def test_process_limit_examples_are_finite(self):
        self.assert_success(self.run_script(17, "17_00", "17_00_00-step-bomb"))
        output = self.assert_success(self.run_script(17, "17_00", "17_00_01-unminify-bomb"))
        self.assertEqual(output.count("node: "), 7)
        self.assertIn("No recursion", output)


if __name__ == "__main__":
    unittest.main()
