# Bash course follow-through

Personal exercises and notes following @yousuckatprogramming's
[Complete Bash Scripting Course](https://course.ysap.sh/).
This is a learning companion, not the official course repository.

This README consolidates the former lesson READMEs and notes into one reference.
The separate [index](./index) file stays as the lesson-by-lesson map of the repository
(which script demonstrates what), alongside [my-notes.md](./my-notes.md),
[useful_commands](./useful_commands) and [resources](./resources). Where the index says `(r) README.md -> "Section"`,
the explanation lives in that section here. Chapter and lesson
numbers follow the existing folders; gaps in numbering are not missing links.
Scripts usually have no extension. Text, CSV, and image files are practice fixtures.

## Getting started

Use **Bash 5.3+** to run every example. Most lessons work on older Bash, but:

| Feature | Minimum Bash |
| --- | --- |
| Associative arrays, `mapfile`, `globstar`, `;&`, `;;&`, case conversion | 4.0 |
| Automatic descriptor allocation with `exec {fd}` | 4.1 |
| Negative indexed-array references, `printf '%(...)T'` | 4.2 |
| `EPOCHSECONDS`, `EPOCHREALTIME` | 5.0 |
| `patsub_replacement` for `&` in replacements | 5.2 |
| Current-shell command substitution, `${ command; }`, `source -p` | 5.3 |

macOS ships an older `/bin/bash` (typically 3.2), and the default interactive shell
may be Zsh. Install a current Bash using your package manager and check the actual
interpreter:

```bash
bash --version
command -v bash
```

On Apple Silicon, Homebrew Bash is commonly `/opt/homebrew/bin/bash`; on Intel
macOS it is commonly `/usr/local/bin/bash`. Use that explicit path if `bash` still
resolves to the system version. `#!/usr/bin/env bash` selects Bash through `PATH`;
it does not guarantee a particular version. Do not run these scripts with `sh`.

Examples also use standard Unix tools (`awk`, `sed`, `grep`, `find`, `sort`,
`uniq`, `cut`, `tr`, `wc`) and, in selected lessons, `xxd`, `hexdump`, `tput`, or
`mkfifo`. GNU/Linux and BSD/macOS utilities can have different options; check local
man pages. Dictionary examples default to `/usr/share/dict/words`; supply another
readable text file when it is absent. `/etc/passwd` examples are read-only and
their output varies by system; macOS does not list every directory-service user there.

### Running a lesson

Unless an example resolves its own fixtures, **change into its lesson folder**:

```bash
cd C03_Control_Flow_and_User_Interaction/03_00_introduction
bash ./03_00_00-hello
bash ./03_00_01-greet
bash ./03_00_02-loop
```

Invoking `bash ./script` needs read permission, not the executable bit. Direct
execution (`./script`) also needs execute permission and a valid shebang.
For interactive lessons, run one script at a time. Do not batch-run the repository:
some examples wait for input, intentionally fail, modify files, ignore Ctrl+C,
or control the terminal. Renaming utilities and `make-files` are maintenance
helpers, not required course exercises; inspect them before use.

### Intentional failures and side effects

| Example | What to expect |
| --- | --- |
| `03_02_00-conditionals` | Waits until `file.txt` exists in the current directory; stop with Ctrl+C. |
| `greater` in user input | Appends greetings to `file.txt`; demonstrates function status 5 separately from output. |
| `04_05_01-arithmetic-gotchas` | A contained subshell exits with status 1; the rest of the lesson continues. |
| `04_05_02-arithmetic-base` | Deliberately evaluates invalid octal `08` and reports an error. |
| `06_00_01-syntax-error` | Deliberately contains `fii`; `bash -n` must reject it. |
| `06_00_02-undefined` | Plain Bash expands unset `baz` to empty; `bash -u` fails. |
| `11_00_01-printf-integers` | Deliberate invalid number arguments produce diagnostics. |
| `12_00_04-pattern-fail` | Demonstrates why `[` cannot do glob-pattern comparison. |
| Trap examples | Some intentionally return 1 or 2, or handle Ctrl+C without exiting. |
| Separate FIFO reader/writer examples | Require a named pipe and block waiting for a peer. |
| Terminal examples | Can emit colors, move the cursor, clear the screen, or ring the bell. |
| Chapter 17 | Safe explanation and finite tree simulation only; no fork bomb is executed. |

## Chapter overview

Find a specific script in the [index](./index); the table below links to the
reference section for each chapter.

| Chapter | Topics |
| --- | --- |
| [01 - Shell fundamentals](#chapter-01-shell-fundamentals-and-file-navigation) | Terminal, shell, streams, files, searching, paging |
| [02 - Core tools](#chapter-02-core-tools-editors-and-permissions) | Manuals, command lookup, Vim, permissions |
| [03 - Control flow](#chapter-03-control-flow-and-user-interaction) | Input, conditions, loops, functions |
| [04 - Advanced constructs](#chapter-04-advanced-bash-constructs) | Case, arrays, IFS, substitution, arithmetic |
| [05 - Text processing](#chapter-05-text-processing-and-data-streams) | cut, tr, sed, awk, grep, find, xargs |
| [06 - Arguments and execution](#chapter-06-arguments-pipelines-and-execution-timing) | Options, tracing, statuses, timing |
| [07 - Execution context](#chapter-07-code-organization-and-execution-context) | Sourcing, subshells, output vs return |
| [08 - Expansion](#chapter-08-parameter-and-array-expansion) | Defaults, case, replacement, trimming, slices |
| [09 - Globbing](#chapter-09-pattern-matching-and-globbing) | Basic/extended patterns and shell options |
| [10 - Brace expansion](#chapter-10-brace-expansion-and-sequence-generation) | Lists, sequences, braces vs globs |
| [11 - Formatting and regex](#chapter-11-formatting-dates-and-regular-expressions) | printf, dates, regex captures, mapfile |
| [12 - Testing and strings](#chapter-12-condition-testing-and-string-evaluation) | test, brackets, numbers, ANSI-C quotes |
| [13 - Signals and IPC](#chapter-13-signals-and-inter-process-communication) | Traps, signals, FIFOs, descriptors |
| [14 - Terminal control](#chapter-14-terminal-control-and-tty-awareness) | Colors, tput, cursor movement, TTY checks |
| [15 - Interactive customization](#chapter-15-shell-prompt-and-interactive-customization) | PS1, history, startup files, Readline |
| [16 - Common pitfalls](#chapter-16-common-pitfalls-and-edge-cases) | Parsing ls, aliases, visible string length |
| [17 - Process limits](#chapter-17-process-explosion-and-system-limits) | Resource exhaustion and safe simulation |

## Chapter 01: Shell fundamentals and file navigation

Lesson folders:
[01_00 Introduction](./C01_Shell_Fundamentals_and_File_Navigation/01_00_introduction/),
[01_01 File manipulation](./C01_Shell_Fundamentals_and_File_Navigation/01_01_basic_file_manipulation/),
[01_03 Searching](./C01_Shell_Fundamentals_and_File_Navigation/01_03_searching_in_files/),
[01_04 Paging](./C01_Shell_Fundamentals_and_File_Navigation/01_04_paging_files/).

### Terminal, shell, and TTY

The terminal emulator displays text and sends keystrokes. Bash is the command
interpreter that parses commands, expands arguments, runs programs, and manages
pipes and redirections. The shell, not the terminal window, provides the
read/evaluate/print loop. Finder is macOS's graphical file manager.

A TTY is a terminal device interface; modern terminal emulators normally use a
pseudo-terminal (PTY). Linux commonly uses `/dev/pts/N`; macOS commonly uses
`/dev/ttysNNN`. `/dev/tty` refers to a process's controlling terminal, if it has one.

```text
keyboard -> terminal emulator -> PTY -> shell -> programs
screen   <- terminal emulator <- PTY <- program output
```

### Files, searching, and paging

```bash
pwd                          # current directory
ls -a                        # include hidden names
mkdir practice               # create a directory
touch practice/example.txt   # create a file or update its timestamps
cp practice/example.txt practice/copy.txt
mv practice/copy.txt practice/renamed.txt
grep -n 'pattern' practice/example.txt
less practice/example.txt
```

These commands create or change files; use a disposable practice directory.
`rm` removes files, normally without a trash/recycle-bin recovery step.

### Standard streams

Processes conventionally inherit stdin (descriptor 0), stdout (1), and stderr
(2), although descriptors can be redirected or closed. They are not necessarily
connected to a keyboard or screen.

| Syntax | Effect |
| --- | --- |
| `command < input.txt` | Read stdin from a file |
| `command > output.txt` | Redirect stdout; create or truncate the file |
| `command >> output.txt` | Append stdout |
| `command 2> error.log` | Redirect stderr separately |
| `command > output.log 2>&1` | Send both streams to the same destination |
| `command &> output.log` | Bash shorthand for the preceding form |
| `command > /dev/null` | Discard stdout, not stderr |
| `command1 \| command2` | Connect command1's stdout to command2's stdin |
| `command1 2>&1 \| command2` | Include stderr in that pipe |

Redirections are processed **left to right**. `2>&1` duplicates the current
destination of descriptor 1; it is not a permanent link that follows later changes.

## Chapter 02: Core tools, editors, and permissions

Lessons:
[02_00 Man pages and 02_01 Programs and commands](#documentation-and-command-lookup),
[02_03 Vim](./C02_Core_Tools_Editors_and_Permissions/02_03_vim_crash_course/),
[02_04 Permissions](./C02_Core_Tools_Editors_and_Permissions/02_04_file_permissions/).

### Documentation and command lookup

```bash
help type                    # Bash builtin help
help '[['                    # Bash conditional syntax
compgen -b                   # list Bash builtin names
type -a ls                   # aliases, functions, builtins, external locations
type -t cd                   # command kind
command -v bash              # what Bash resolves
man ls                       # installed manual
man 5 passwd                 # a particular manual section
man -k copy                  # search manual descriptions
```

Manual sections commonly include 1 commands, 2 system calls, 3 library functions,
4 devices, 5 file formats, 6 games, 7 miscellaneous, and 8 administration.
Use `help` for Bash builtins; external `which` does not reliably describe Bash's
aliases or functions. `type -y` is not a Bash option.

Aliases are expanded while reading commands. For ordinary command names without
slashes, execution lookup normally checks functions, builtins, then hashed/PATH
executables. Builtins/functions normally run in the current shell, but a pipeline
or explicit subshell can isolate them. External programs execute in a separate
process, except when `exec` replaces the current shell.

In `less` or a typical man pager: `j`/`k` move, Space advances, `b` goes back,
`g`/`G` select start/end, `/pattern` searches, `n` repeats, and `q` quits.
`PAGER` selects a general pager and `MANPAGER` a man-specific one:

```bash
export PAGER=less
export MANPAGER=less
```

### Vim

Use the [Vim cheat sheet](./C02_Core_Tools_Editors_and_Permissions/02_03_vim_crash_course/02_03_00-vim-cheat-sheet)
and [variable/substitution script](./C02_Core_Tools_Editors_and_Permissions/02_03_vim_crash_course/02_03_01-script.sh).
Normal mode handles commands; `i` enters Insert mode, Escape returns to Normal,
`v` selects text, and `:` opens a command. Start with `h/j/k/l`, `w/b`, `gg/G`,
`/text`, `dd`, `yy`, `p`, `u`, `:w`, `:q`, and `:q!`.

### Permissions

`ls -l` shows file type and owner/group/other permission triplets. `r=4`, `w=2`,
and `x=1`, so 755 is `rwxr-xr-x`, 644 is `rw-r--r--`, and 700 is owner-only `rwx`.
Use `chmod u+x script` to add owner execute permission or `chmod 755 script`
to set a complete mode. `chown owner:group file` changes ownership where permitted.

For regular files: read accesses content, write modifies it, execute permits
execution. For directories: read lists names, execute searches/traverses, and
write together with execute allows creating/removing entries. Deletion usually
depends on the parent directory's permissions, not the file's write bit.

`umask` removes permission bits from the requested creation mode: with 022,
ordinary files requested as 666 become 644 and directories requested as 777 become
755. It is a mask, not decimal subtraction. Special bits include setuid (owner
identity for supported executables), setgid (group identity or directory group
inheritance), and sticky (directory deletion restrictions). Do not experiment
with ownership or special permissions on system files.

## Chapter 03: Control flow and user interaction

Lesson folders:
[03_00 Introduction](./C03_Control_Flow_and_User_Interaction/03_00_introduction/),
[03_01 User input](./C03_Control_Flow_and_User_Interaction/03_01_user_input/),
[03_02 Conditionals](./C03_Control_Flow_and_User_Interaction/03_02_conditionals/),
[03_03 For loops](./C03_Control_Flow_and_User_Interaction/03_03_for_loops/),
[03_04 Input/output](./C03_Control_Flow_and_User_Interaction/03_04_input_output/),
[03_05 Recap](./C03_Control_Flow_and_User_Interaction/03_05_recap/).

`if`, `while`, and `until` test **command exit statuses**: 0 is success, nonzero
is failure. `true` returns 0, `false` returns 1, and `:` does nothing successfully.
`while` continues on success; `until` continues on failure.

Double-quote expansions to preserve spaces and prevent filename expansion:

```bash
text='hello    world'
printf '%s\n' "$text"
for name in "$@"; do
    printf 'hello %s\n' "$name"
done
```

`$#` is the number of positional arguments. `"$@"` supplies each argument as a
separate word; it is not itself a normal array variable.
`for ((i=0; i<5; i++))` is an arithmetic/C-style loop.

### Reading input without losing data

`read` reads one line per call. `-r` disables backslash processing; `IFS=` prevents
trimming leading/trailing IFS whitespace. At EOF, `read` returns nonzero but can
still assign the final unterminated line:

```bash
while IFS= read -r line || [[ -n $line ]]; do
    printf '%s\n' "$line"
done < input.txt
```

The [read-input example](./C03_Control_Flow_and_User_Interaction/03_04_input_output/03_04_01-read-input)
feeds the same unterminated text to two loops so the difference is observable.
Use `cat` for copying a whole stream; a shell loop is useful when each line needs
shell logic but is usually slower.

Function variables are global unless declared `local`; Bash locals use dynamic
scope and are visible to called functions. `return` leaves a function or a sourced
file; `exit` terminates the executing shell/script. Keep output and status separate.

## Chapter 04: Advanced Bash constructs

Lesson folders:
[04_00 Case](./C04_Advanced_Bash_Constructs/04_00_case_statements/),
[04_01 Indexed arrays](./C04_Advanced_Bash_Constructs/04_01_indexed_arrays/),
[04_02 Associative arrays](./C04_Advanced_Bash_Constructs/04_02_associative_array/),
[04_03 IFS](./C04_Advanced_Bash_Constructs/04_03_ifs_variable/),
[04_04 Command substitution](./C04_Advanced_Bash_Constructs/04_04_command_substitution/),
[04_05 Arithmetic](./C04_Advanced_Bash_Constructs/04_05_arithmetic_expression/),
[04_06 Process substitution](./C04_Advanced_Bash_Constructs/04_06_process_substitution/),
[04_07 Recap](./C04_Advanced_Bash_Constructs/04_07_chapter_recap/).

### Case and arrays

Case patterns are shell patterns, not regular expressions:
`;;` stops after the matching branch; `;&` executes the next branch body without
testing its pattern; `;;&` resumes testing subsequent patterns.

Variable names use letters, digits, and underscores, and cannot start with a digit.
Hyphens are invalid in array variable names.

```bash
array=(foo bar 'hello world')
copy=("${array[@]}")
printf '%s\n' "${copy[@]}"     # separate elements
printf '%s\n' "${copy[*]}"     # one joined word
printf '%d\n' "${#array[@]}"   # element count
printf '%d\n' "${#array[0]}"   # first element's string length
declare -p array              # inspect attributes and contents
declare -A values=([foo]=1 [bar]=2)
for key in "${!values[@]}"; do
    printf '%s=%s\n' "$key" "${values[$key]}"
done
```

`${array}` refers to element 0, not the whole array. Associative-array iteration
order is unspecified and keys cannot be empty. `declare -a` makes indexed-array
intent explicit; `declare -A` is required for associative arrays.

Quoted `"${array[*]}"` joins elements using the first character of `IFS`.
Unquoted `*` **and** `@` expansions undergo word splitting and globbing, so do not
use them to preserve array elements. Default IFS is space, tab, and newline:

```bash
( IFS=,; printf '%s\n' "${array[*]}" )
```

The parentheses isolate the changed IFS from the caller.

### Command substitution

`output=$(command)` captures stdout, removes trailing newlines, and normally runs
the command in a subshell. It stores **output**, not a command to execute later.
Backticks also capture output, but are harder to nest and quote; prefer `$()`.
Single-quoted `'whoami'` is just literal text.

| Form | Captures stdout | Variable changes reach caller |
| --- | --- | --- |
| `$(command)` | Yes | No |
| Backticks around a command | Yes | No |
| `${ command; }` (Bash 5.3+) | Yes | Yes |
| Direct function call | No capture by itself | Yes |

The [mini-program](./C04_Advanced_Bash_Constructs/04_04_command_substitution/04_04_00-mini_program)
demonstrates all three execution contexts and reports the 5.3 requirement.

### Arithmetic and bases

`$((expression))` produces an integer value. `((expression))` is a command:
status 0 if the value is nonzero, status 1 if zero. Variables can be referenced
without `$` inside arithmetic. Operators include `++i`, `i++`, `*=`, `<<`, `>>`,
and `condition ? a : b`.

Unset variable names normally evaluate to zero (unless nounset changes that).
This does **not** mean arbitrary nonnumeric strings become zero: Bash recursively
interprets variable values as arithmetic expressions; invalid expressions fail.
Validate numeric user input before using it as arithmetic.

`((i++))` returns the old value: starting at zero gives status 1 and can terminate
a `set -e` script. Pre-increment avoids that particular zero-counter case, but
`((++i))` also fails if the new value is zero. `set -e` has context-dependent
exceptions; it is not a substitute for explicit error handling.

Leading zero means octal: `010` is decimal 8; `08` is invalid. For validated
unsigned digit strings, `10#$value` forces decimal. Other examples:
`$((2#1011))` is 11, `$((8#17))` is 15, `$((16#ff))` is 255, and `$((36#z))` is 35.

### Process substitution and pipelines

`<(command)` exposes command output through a file-like path such as `/dev/fd/63`.
Read it with `cat <(uname)`, not `cat -f`. A loop fed by a pipe normally runs in a
subshell, so its counter changes do not survive:

```bash
count=0
while IFS= read -r line || [[ -n $line ]]; do
    ((count+=1))
done < <(printf '%s\n' foo bar)
printf 'found %d lines\n' "$count"
```

Here the loop stays in the current shell. With `lastpipe` enabled and job control
disabled, Bash can run the last pipeline component in the current shell instead.
Process-substitution producer failures are not automatically the loop's status.
`<<< "$text"` supplies a here-string and adds a newline, even for empty text.
`for word in "$text"` runs once for the whole string; unquoted `$text` splits and
globs it, which is not a reliable way to iterate lines.

The recap accepts `indexed`, `associative`, or `commands`. Its command exercise
only permits `pwd`, `whoami`, and `uname`; do not turn arbitrary input into code.

## Chapter 05: Text processing and data streams

Examples:
[05_00 cut and tr](./C05_Text_processing_and_Data_Streams/05_00_cut_and_tr/05_00_cut_and_tr),
[05_01 sed, awk, and grep](./C05_Text_processing_and_Data_Streams/05_01_sed_awk_and_grep/05_01_sed_awk_and_grep),
[05_02 find and xargs](./C05_Text_processing_and_Data_Streams/05_02_find_command/05_02_find_command).
They default to repository fixtures and do not modify them.

`cut` selects delimiter-separated fields or character positions:
`cut -d: -f1,7 /etc/passwd`, `cut -d: -f1-3 /etc/passwd`, and
`cut -c1-5 input.txt`. `-s` suppresses lines without the delimiter.
`tr` transforms a character stream: `tr '[:lower:]' '[:upper:]'`,
`tr -d '[:digit:]'`, `tr -d '[:space:]'`, `tr -s ' '`, or `tr -s '\n'`.
For example, `printf '%s\n' "$PATH" | tr ':' '\n'` displays PATH entries.

`sed -n '2,4p' input.txt` prints a line range. Substitution need not use `/`:
`sed -e 's/foo/bar/' -e 's#bash#fish#' input.txt`. Without `-i`, output goes to
stdout and the original file is unchanged.

`awk` uses whitespace-separated fields by default:
`$0` is the whole record, `$1` the first field. `awk -F: '{print $1, $7}' /etc/passwd`
uses colon-separated input and a space between output fields. In contrast,
`print $1 $7` concatenates the values. A condition can select records:

```bash
awk -F: '$1 == "root" {printf "%s uses %s\n", $1, $7}' /etc/passwd
```

`grep -F` matches literal text; `grep -E` uses extended regular expressions.
`grep -c` counts matching lines, not total matches. A no-match status of 1 is not
an I/O error; status 2 indicates an error. `uniq` only combines adjacent repeats:
sort first when counting values globally. `wc -l` counts newline characters,
`wc -w` words, `wc -c` bytes, and `wc -m` characters (locale dependent).

[simple.csv](./C05_Text_processing_and_Data_Streams/simple.csv) works for basic
comma splitting. [complex.csv](./C05_Text_processing_and_Data_Streams/complex.csv)
contains quoted commas: neither `cut -d,` nor `awk -F,` is a general CSV parser.
Use a CSV-aware tool for quoted fields. Do not edit `/etc/passwd` as an exercise;
account management belongs to platform tools such as `chsh` or Linux `usermod`.

### Finding files and passing filenames safely

```bash
find . -type f -name '*.txt' -exec printf 'Found: %s\n' {} \;
find . -type f -name '*.txt' -exec printf 'Found: %s\n' {} +
find . -type f -name '*.txt' -print0 |
    xargs -0 -I {} printf 'Found: %s\n' {}
printf '%s\n' a b c d | xargs -n 2 printf '<%s> <%s>\n'
```

Quote `*.txt` so `find` receives the pattern. `\;` invokes the command once per
match; `+` batches filenames. Plain newline-delimited `find | xargs` breaks on
whitespace, quotes, and embedded newlines. `-print0` with `-0` preserves names.
`xargs -t` prints the command it executes; `-I` selects an insertion placeholder.
These examples print names instead of deleting files.

## Chapter 06: Arguments, pipelines, and execution timing

Examples: [06_00 Bash arguments](./C06_Arguments_Pipelines_and_Execution_Timing/06_00_bash_arguments/).

`--` stops option parsing **for commands that support it**:
`grep -- '-pattern' input.txt`. Forward arguments as `command -- "$@"` where
appropriate. `set -- arg1 arg2` replaces shell positional parameters; `shift`
removes the first one. A name beginning with `-` can also be passed as `./-name`.

```bash
bash -n ./06_00_00-simple-script       # parse only
bash -x ./06_00_00-simple-script       # trace AND execute
bash -u ./06_00_02-undefined           # error on unset baz (intentional)
```

`set -x`/`set +x` enable/disable tracing within a script; `PS4` changes the trace
prefix. Traces can reveal secrets, so do not enable them around sensitive values.
`-n` checks syntax, not command availability, file paths, or runtime expansions.

A pipeline normally returns its last command's status. `set -o pipefail` makes
it return the rightmost nonzero status, or zero if all commands succeed.
Save `PIPESTATUS` immediately: any subsequent command updates it.

```bash
false | true
statuses=("${PIPESTATUS[@]}")
printf 'pipeline components: %s\n' "${statuses[*]}"  # 1 0
```

Bash's `time` keyword measures a command or pipeline: `real` is elapsed wall time,
`user` is user-space CPU time, and `sys` is kernel CPU time. CPU totals can exceed
elapsed time when processes run in parallel.

## Chapter 07: Code organization and execution context

Lesson folders:
[07_00 Sourcing](./C07_Code_Organization_and_Execution_Context/07_00_sourcing_code/),
[07_01 Braces vs parentheses](./C07_Code_Organization_and_Execution_Context/07_01_curly_vs_parens/),
[07_02 Return vs output](./C07_Code_Organization_and_Execution_Context/07_02_return_vs_output/),
[07_03 Recap](./C07_Code_Organization_and_Execution_Context/07_03_chapter_recap/).
Shared functions are in [lib](./lib/).

`source file` (or `. file`) executes a file in the current shell: variables,
functions, directory changes, and shell options can affect the caller. Only source
trusted files. Executing `bash file` starts a separate Bash process, so changes
do not alter the parent shell.

Sourcing examples locate the library relative to `${BASH_SOURCE[0]}`, not the
working directory. Arguments after a sourced filename become positional parameters
while the file runs. Bash 5.3+ additionally supports `source -p directories file`
to search a colon-separated directory list; the search-path example checks this
version requirement. Libraries use
`if ! (return 2>/dev/null); then ...; fi` to run demo calls only when executed:
`return` is valid in a sourced file/function, but not at the top of a directly
executed script.

`{ commands; }` groups commands in the current shell; `( commands )` isolates them
in a subshell. Likewise, `function_name() { ...; }` normally uses the current shell,
while `function_name() ( ... )` uses a subshell. Pipeline context can still isolate
a brace group.

### Output is not a return value

A function's stdout carries text; its status carries success/failure.
`return 300` becomes status 44 (300 modulo 256). Capture status immediately:

```bash
output=$(my_function)
status=$?
```

Command substitution captures stdout, not stderr. Redirection order matters:
`my_function 1>/dev/null 2>&1` discards both streams;
`my_function 2>&1 1>/dev/null` captures only stderr when inside `$()`.

The account recap parses `/etc/passwd` with `IFS=:` and an associative array.
UID 1000 as a regular-user cutoff is a Linux convention, not a universal rule.

## Chapter 08: Parameter and array expansion

Lesson folders:
[08_00 Parameter expansion](./C08_Parameter_and_Array_Expansion/08_00_parameter_expansion/),
[08_01 Array expansion](./C08_Parameter_and_Array_Expansion/08_01_array_expansion/).

| Form | Meaning |
| --- | --- |
| `${value:-default}` | Use default if unset or empty; do not assign |
| `${value:=default}` | Assign default if unset or empty |
| `${value:?message}` | Report an error if unset or empty |
| `${value:+other}` | Use other only if set and nonempty |
| `${value-default}`, `${value?message}` | Without `:`, test unset only |
| `${#value}` | String character length |
| `${value^}`, `${value,}` | Change case of the first character |
| `${value^^}`, `${value,,}` | Change case of all characters |
| `${value^^[sm]}` | Uppercase characters matching the one-character pattern |
| `${value/pattern/replacement}` | Replace first match |
| `${value//pattern/replacement}` | Replace all matches |
| `${value/#pattern/replacement}` | Replace matching prefix |
| `${value/%pattern/replacement}` | Replace matching suffix |

`${value^a}` tests only the **first character** against `a`; it does not search for
the first `a` elsewhere. Replacement patterns are globs, not regexes, and expansion
does not change the original variable unless assigned back.
With Bash 5.2+ `patsub_replacement` enabled, unquoted `&` in replacement text
inserts the match; escape it as `\&` for a literal ampersand.

### Trimming and slicing

For `value=abc/def/ghi`:

| Expansion | Result | Rule |
| --- | --- | --- |
| `${value%/*}` | `abc/def` | Shortest suffix match |
| `${value%%/*}` | `abc` | Longest suffix match |
| `${value#*/}` | `def/ghi` | Shortest prefix match |
| `${value##*/}` | `ghi` | Longest prefix match |

`%` trims from the right and `#` from the left; doubling chooses the longest
match. `${path%/*}` and `${path##*/}` are dirname/basename-like for simple paths,
not full replacements for those commands (no slash, root, and trailing slashes
need special handling).

`${value:offset:length}` selects a substring; length is a count, not an end index.
`${value: -1}` selects the last character; the space distinguishes a negative
offset from `:-`. `"${array[@]:2:4}"` selects four array elements starting at
offset 2; `"${array[@]//a/X}"` replaces within each element.

## Chapter 09: Pattern matching and globbing

Lesson folders:
[09_00 Basic globbing](./C09_Pattern_Matching_and_Globbing/09_00_basic_globbing/),
[09_01 Extended globbing](./C09_Pattern_Matching_and_Globbing/09_01_extended_globbing/),
[09_02 Glob options](./C09_Pattern_Matching_and_Globbing/09_02_glob_shell_options/).

Globs select existing pathnames: `*` matches zero or more characters, `?` one,
`[abc]` one from a set, `[a-z]` a locale-dependent range, and `[!abc]` or `[^abc]`
a negated set. Ordinary `*` does not cross `/` or include leading-dot names.
Quote the directory part but leave the pattern active: `"$path"/*.txt`.

| Option | Effect |
| --- | --- |
| `shopt -s extglob` | Enable extended patterns |
| `shopt -s nullglob` | Remove an unmatched pattern instead of keeping it literal |
| `shopt -s failglob` | Report an expansion error for an unmatched pattern |
| `shopt -s dotglob` | Include leading-dot names |
| `shopt -s globstar` | Let `**` recursively match directories/pathnames |

`?(pat)` matches zero or one occurrence, `*(pat)` zero or more, `+(pat)` one or
more, `@(pat)` exactly one alternative, and `!(pat)` everything except the pattern.
Alternatives are separated with `|`, for example `@(foo|bar).txt`.

Enable extglob **before parsing** commands/functions containing its patterns.
The standalone lesson enables it before its pattern lines; for syntax-only checks,
use `bash -O extglob -n script`. The
[glob-options example](./C09_Pattern_Matching_and_Globbing/09_02_glob_shell_options/09_02_00-glob-options)
compares unmatched patterns and hidden files, and shows recursive matching.
`nullglob` can leave a command with no arguments; use arrays/loops to handle that
case instead of accidentally invoking a tool on the current directory.

History expansion (`set -H`/`set +H`) is independent of globbing and normally
disabled in scripts. See [interactive history](#history-expansion).

## Chapter 10: Brace expansion and sequence generation

Lesson folders:
[10_00 Brace expansion](./C10_Brace_Expansion_and_Sequence_Generation/10_00_brace_expansion/),
[10_01 Braces and globs](./C10_Brace_Expansion_and_Sequence_Generation/10_01_braces_and_globbing/),
[10_02 Numeric sequences](./C10_Brace_Expansion_and_Sequence_Generation/10_02_numeric_brace_expansion/).

Brace expansion generates strings without looking at the filesystem:
`{foo,bar,baz}.{txt,jpg}` makes six names even if none exists.
Use no unquoted spaces inside a comma list; `{hello, world}` is split into separate
shell words and is not the intended list. Quoted `"{foo,bar}"` stays literal.

`{1..6}` and `{a..f}` make integer/letter sequences; `{1..10..3}` adds a step.
Brace expansion occurs before parameter expansion, so `{1..$max}` cannot create
a dynamic range. Use `for ((i=1; i<=max; i++))` instead.

Combining braces and globs first generates patterns, then matches files.
Without nullglob, an unmatched `*.mov` remains a literal argument; this is not
evidence that a `.mov` file exists.

## Chapter 11: Formatting, dates, and regular expressions

Lesson folders:
[11_00 printf](./C11_Formatting_Dates_and_Regular_Expressions/11_00_understanding_printf/),
[11_01 Dates](./C11_Formatting_Dates_and_Regular_Expressions/11_01_date_formatting/),
[11_02 Regex](./C11_Formatting_Dates_and_Regular_Expressions/11_02_regular_expressions/),
[11_03 mapfile](./C11_Formatting_Dates_and_Regular_Expressions/11_03_using_mapfile/).

### printf

Use a fixed format and pass data as arguments: `printf '%s\n' "$text"`, not
`printf "$text"` (data could contain format directives).

| Format | Meaning |
| --- | --- |
| `%s` | String |
| `%d`, `%o`, `%x`, `%X` | Decimal, octal, lowercase/uppercase hexadecimal |
| `%10s` | Right-justify to minimum width 10 |
| `%-10s` | Left-justify to minimum width 10 |
| `%010d` | Zero-pad integer to minimum width 10 |
| `%*s` / `%-*s` | Width supplied as an argument |
| `%b` | Interpret backslash escapes in the argument |
| `%q` | Quote a value for reuse as Bash input |

`printf -v result 'hello %s' Dave` writes to a variable. `printf` reuses its format
for extra arguments. Numeric inputs recognize leading-zero octal and `0x` hex;
`printf '%d\n' $((10#08))` forces decimal 8 through arithmetic first.
`%b` emits bytes/control characters, not hexadecimal numeric notation:
`printf '%b' '\x61' '\x0a'` prints `a` and a newline.
Inspect bytes with `xxd` or `hexdump -C`; `\a` may ring the terminal bell.

### Dates and clocks

`date +'%Y/%m/%d %H:%M:%S'` formats the current date. Bash's
`printf '%(%Y/%m/%d %H:%M:%S)T\n' -1` uses strftime formatting:
`-1` means now, `-2` the shell's start time, and nonnegative integers epoch seconds.
See `man strftime`. `SECONDS` measures shell elapsed time; `EPOCHSECONDS` and
`EPOCHREALTIME` expose epoch time (the latter with microsecond precision).
Locale and timezone affect output; use `TZ=UTC` for reproducible examples.

### Regex and captures

Use an unquoted regex variable on the right of `=~`:

```bash
regex='^(dave|joe)$'
if [[ dave =~ $regex ]]; then
    printf 'whole match: %s; group 1: %s\n' \
        "${BASH_REMATCH[0]}" "${BASH_REMATCH[1]}"
fi
```

Quoting the entire regex expansion makes it literal.
`BASH_REMATCH[0]` is the whole match; `[1]`, `[2]`, etc. are capture groups.
Read captures after a successful match; subsequent matches can replace them.
The image examples extract a description and `YYYY-MM-DD` from filenames with
spaces. A date-shaped regex does not validate calendar dates.

### mapfile

`mapfile array < data.txt` reads lines, retaining delimiters.
`mapfile -t array` strips the newline, `-n 2` limits to two lines, and
`-C callback -c 1` invokes a callback for each line, passing the target index and
line before assignment. `readarray` is a synonym. A portable Bash-loop alternative:

```bash
array=()
while IFS= read -r line || [[ -n $line ]]; do
    array+=("$line")
done < data.txt
```

## Chapter 12: Condition testing and string evaluation

Lesson folders:
[12_00 Brackets vs test](./C12_Condition_Testing_and_String_Evaluation/12_00_brackets_vs_test/),
[12_01 Special strings](./C12_Condition_Testing_and_String_Evaluation/12_01-special-strings/).

`test` and `[` are commands (Bash builtins, often also external executables).
`[` needs a separate closing `]`. Quote expansions and use `=` for portable string
equality: `[ "$name" = Dave ]`. `[[ ... ]]` is Bash syntax, avoids word splitting
and filename expansion on its operands, and supports pattern and regex matching.

`[[ $file == *.jpg ]]` matches a pattern; `[[ $file == '*.jpg' ]]` compares the
literal string `*.jpg`. `[ "$file" = "*.jpg" ]` is also literal comparison, not
a filename check. Use `[[ -f $file ]]` to test whether it is a regular file.
`[ $file == *.jpg ]` can expand filenames into too many arguments.

`[[ $b > $a ]]` compares strings, not numbers. For integers, use
`[[ $b -gt $a ]]` or `(( b > a ))`. With 9 and 10, lexical and numeric order differ.

Single quotes preserve literal text; double quotes allow variable, command, and
arithmetic expansion but do not generally interpret `\n` or `\t`.
ANSI-C quotes `$'...'` interpret escapes without expanding `$variables`:

```bash
text=$'hello\tworld\n'
printf '%s' "$text"
```

`$"..."` is locale translation syntax, **not** ANSI-C quoting.
`\v` is vertical tab; `\b` is backspace. Backspace affects terminal rendering but
does not remove bytes from the string. Always quote the resulting variable when
preserving whitespace.

## Chapter 13: Signals and inter-process communication

Lesson folders:
[13_00 Traps and signals](./C13_Signals_and_Inter-Process_Communication/13_00_trap_signals/),
[13_01 Named pipes](./C13_Signals_and_Inter-Process_Communication/13_01_named_pipes/).

Signals notify processes of events: SIGINT commonly comes from Ctrl+C, SIGTERM
requests termination, and SIGKILL forces termination. SIGKILL and SIGSTOP cannot
be caught or ignored. `trap 'commands' INT TERM` installs handlers; `trap -l`
lists signals and `help trap` explains syntax.

`EXIT` and `DEBUG` are Bash events, not Unix signals. EXIT runs when Bash exits
normally or through `exit`; it cannot guarantee cleanup after SIGKILL or every
signal termination. Trap INT/TERM explicitly when controlled cleanup is required.
A cleanup handler's explicit `exit` can override the original status. DEBUG runs
before simple commands and certain compound constructs; propagation into functions
depends on tracing settings.

The Ctrl+C example intentionally keeps running. From another terminal identify its
PID and use `kill PID` (SIGTERM); Ctrl+Z suspends rather than backgrounds execution.
Use `jobs`, `fg`, and `bg` to inspect/resume jobs. SIGINFO/Ctrl+T is a BSD/macOS
feature, not a portable Linux signal; behavior depends on the terminal and handler.

### FIFOs and descriptors

`mkfifo new_pipe` creates a named pipe, not a regular file. Opening it normally
blocks until the other side opens it; reading reaches EOF when all writers close.
The basic reader ends at EOF; the forever reader reopens the FIFO for later writers.

To practice, work in a disposable directory. Create `new_pipe`, start the reader
in one terminal and the writer in another using their absolute script paths:
`bash /path/to/13_01_00-basic-reader ./new_pipe` and
`bash /path/to/13_01_02-client-writer Dave ./new_pipe`.
Stop the writer with Ctrl+C and remove only the FIFO you created.

The [all-in-one example](./C13_Signals_and_Inter-Process_Communication/13_01_named_pipes/13_01_03-all-in-one)
creates a private FIFO, opens it read/write, starts three finite clients, reads
three messages with a timeout, waits for them, closes the descriptor, and removes
its own resources. Message order is unspecified. Keeping a write end open prevents
EOF, which is why this example has an explicit message count.
Read/write FIFO opening works on Linux/macOS but is not portable to every OS.

| Syntax | Effect |
| --- | --- |
| `exec command` | Replace current shell with command |
| `exec {fd}>file` | Allocate a descriptor for writing |
| `exec {fd}<file` | Allocate one for reading |
| `exec {fd}<>file` | Open for reading and writing |
| `exec {fd}>&1` | Duplicate stdout |
| `exec {fd}<&0` | Duplicate stdin |
| `exec {fd}>&-` | Close the descriptor |

Without a command, `exec` changes descriptors in the current shell.

Opening a FIFO read/write with `exec {fd}<>pipe` (as the all-in-one script does):

```text
        +---------------------+
        |   Your Bash Script  |
stdin --| fd 0                |
stdout -| fd 1                |
stderr -| fd 2                |
        |                     |
        | fd 10 (read+write)  |-------+
        +---------------------+       |
                                      v
                                +-----------+
                                |   FIFO    |
                                |  "pipe"   |
                                +-----------+
```

Bash picks the actual descriptor number (10 or higher) when you use `{fd}`.

## Chapter 14: Terminal control and TTY awareness

Lesson folders:
[14_00 Colors](./C14_Terminal_Control_and_TTY_Awarness/14_00_color_output/),
[14_01 Cursor commands](./C14_Terminal_Control_and_TTY_Awarness/14_01_cursor_commands/),
[14_02 TTY detection](./C14_Terminal_Control_and_TTY_Awarness/14_02_is_a_tty/).
The original folder spelling is retained to avoid breaking existing paths.

### ANSI sequences and tput

An escape sequence is data interpreted by the terminal emulator. `\e` represents
ESC in Bash ANSI-C strings or printf formats, not ordinary double-quoted assignment.
`printf '\e[33mYellow\e[0m\n'` sets yellow and then resets attributes.
SGR sequences end in `m`: 1 is bold, 30-37 basic foreground, 40-47 background,
38;5;N indexed foreground, 48;5;N indexed background,
38;2;R;G;B true-color foreground, and 0 reset. Support varies by terminal.

`tput` queries terminfo using `TERM`; `infocmp` shows capabilities.
It can fail if TERM is unset/unknown or the capability is unavailable.

| Capability | Effect |
| --- | --- |
| `bold`, `dim`, `smul`, `rmul`, `rev`, `invis`, `blink` | Text attributes |
| `sgr0` | Reset attributes |
| `setaf N`, `setab N` | Foreground/background |
| `cup row col` | Move cursor (zero-based coordinates) |
| `sc`, `rc` | Save/restore cursor |
| `home`, `clear` | Home cursor / clear screen |
| `civis`, `cnorm` | Hide / restore normal cursor visibility |
| `cols`, `lines`, `longname` | Terminal information |
| `el`, `ed`, `dl1`, `il1` | Erase line/screen, delete/insert line |

Raw `ESC[row;colH` uses one-based coordinates, unlike `tput cup`.
Always restore colors/attributes and cursor visibility after changing them.

### Detect the descriptor you actually use

`[[ -t 1 ]]` tests whether stdout is a terminal; `[[ -t 0 ]]` checks stdin and
`[[ -t 2 ]]` checks stderr. A pipe or redirected file normally makes stdout
non-TTY, even when stdin is a terminal. The TTY examples emit plain text when piped
and reset attributes when emitting color. TTY presence and an interactive shell
are related but distinct; `bash -i` explicitly requests interactive behavior.

SSH can allocate a PTY for interactive programs. Container CLI `-i` commonly keeps
stdin open and `-t` allocates a pseudo-terminal. `sudo` normally reads a password
from a terminal, but can be configured for askpass or `-S`; it is incorrect to say
password input is always TTY-only. Do not pipe or store passwords in course examples.

## Chapter 15: Shell prompt and interactive customization

Consolidated reference lessons:
[15_00 PS1 and 15_01 Customizing Bash](#prompt-and-startup-files),
[15_02 Readline](#readline-shortcuts).
These are interactive-shell reference topics, not standalone scripts.

### Prompt and startup files

PS1 defines the primary interactive prompt. `\u` is username, `\h` short hostname,
`\w` working directory, and `\$` displays `$` or `#` for root.
Wrap **non-printing color sequences**, not visible text, in `\[` and `\]`:

```bash
PS1='\[\e[31m\]\u@\h:\w\$\[\e[0m\] '
```

Without wrappers, Bash miscalculates prompt width and line editing/wrapping breaks.
Interactive non-login Bash reads `~/.bashrc`; a login shell reads `/etc/profile`
and the first available of `~/.bash_profile`, `~/.bash_login`, `~/.profile`.
A login setup can explicitly source `.bashrc`. These files are not Zsh startup files.

Useful `shopt` options include `cdspell` (minor directory spelling corrections),
`checkwinsize` (update terminal size), `extglob`, `autocd`, and `dirspell`.
Check availability with `shopt option`; do not silently suppress unsupported options.
BSD/macOS `ls -G` uses `LSCOLORS` foreground/background pairs for file types;
GNU `ls --color` uses `LS_COLORS` instead.

Aliases are shortcuts, not argument-aware functions. In an interactive shell,
`alias ll='ls -l'` is fine. `command ls` bypasses a function named ls and avoids
alias expansion on the literal ls word; `\ls` suppresses alias expansion but does
not bypass a function. macOS-only aliases involving `system_profiler` should only
be defined after `command -v system_profiler` succeeds.

### History expansion

History expansion normally runs in interactive Bash before ordinary shell
expansion. `set -H` enables it; `set +H` disables it. Inspect expansion before
executing unfamiliar history substitutions.

| Event | Meaning |
| --- | --- |
| `!!` | Previous command |
| `!n`, `!-n` | Absolute / relative history entry |
| `!string`, `!?string?` | Recent command starting with / containing string |
| `!^`, `!$`, `!*` | Previous command's first / last / all arguments |

General syntax is event, word selector, then modifiers, for example `!!:$:p`.
Word selectors include `0` (command), `n`, `x-y`, `^`, `$`, and `*`.
Modifiers include `:p` (print only), `:s/old/new/` (first substitution),
`:gs/old/new/` (all substitutions), `:h` (directory), `:t` (basename),
`:r` (remove extension), and `:e` (extension).

### Readline shortcuts

These describe the usual Emacs editing mode; custom bindings/Vi mode differ.

| Keys | Action |
| --- | --- |
| Ctrl+P / Up, Ctrl+N / Down | Previous / next history entry |
| Ctrl+R | Reverse history search |
| Alt+F / Alt+B | Forward / backward word |
| Ctrl+F / Ctrl+B | Forward / backward character |
| Alt+T / Ctrl+T | Transpose words / characters |
| Ctrl+W | Delete previous whitespace-delimited word |
| Ctrl+U | Delete to the beginning of the line |

Escape followed by a key can substitute for Alt/Meta when terminal bindings
intercept it.

## Chapter 16: Common pitfalls and edge cases

Lesson folders:
[16_00 Parsing ls](./C16_Common_Pitfalls_and_Edge_Cases/16_00_pitfall_ls/),
[16_01 Aliases with arguments](./C16_Common_Pitfalls_and_Edge_Cases/16_01_aliases_with_arguments/),
[16_02 String length](./C16_Common_Pitfalls_and_Edge_Cases/16_02_pitfall_string_length/).

Do not use `for file in $(ls files)`: command substitution, word splitting, and
globbing corrupt filenames containing spaces/newlines or wildcard characters.
Use `shopt -s nullglob` and `for file in ./files/*; do ...; done`, quoting `"$file"`
when passing it on. Use `find -print0` for recursive filename streams.

Use a function, not an alias, when you need parameters:
`greet() { printf 'hello %s\n' "$1"; }`.
Aliases are normally not expanded in noninteractive scripts.

`${#text}` counts characters in the stored string, not terminal display columns.
For `text=$'\e[33mHello World\e[0m'`, the result is 20: 11 printable ASCII
characters plus 9 control-sequence characters. `printf '%s' "$text" | wc -c`
also counts those bytes; `echo "$text" | wc -c` includes the added newline (21).
For non-ASCII text, character count, byte count, and display width can all differ.
Keep plain text separate from formatting when measuring visible content.

## Chapter 17: Process explosion and system limits

Examples:
[17_00 Explanation](./C17_Process_Explosion_and_System_Limits/17_00_forkbomb/17_00_00-step-bomb),
[17_00 Finite simulation](./C17_Process_Explosion_and_System_Limits/17_00_forkbomb/17_00_01-unminify-bomb).

Unbounded recursive process creation can exhaust process slots, CPU, and memory
and make a machine unusable. **Do not execute a fork bomb**, including on shared
machines. The examples now explain the risk and print a finite depth-2 binary tree
(1 + 2 + 4 = 7 nodes) without recursion or spawning child jobs.

`ulimit -a` shows shell resource limits; `ulimit -u` reports the process limit on
systems supporting it. Limits and their enforcement vary by OS. Do not change
limits or assume they make destructive experiments safe.

## Validation

Run the dependency-free regression checks with Python 3 and Bash 5.3+:

```bash
python3 -m unittest discover -s tests -v
```

If needed, select the interpreter explicitly:

```bash
BASH_UNDER_TEST=/opt/homebrew/bin/bash python3 -m unittest discover -s tests -v
```

The checks validate all Bash lesson syntax (except the labeled syntax-error
exercise), README links/index coverage, and corrected behavior using disposable
fixtures. They do not batch-execute interactive, terminal-mutating, or maintenance
scripts.

## Resources

- [Course website](https://course.ysap.sh/)
- [Course video](https://www.youtube.com/watch?v=Sx9zG7wa4FA)
- [Creator's YouTube channel](https://www.youtube.com/@yousuckatprogramming)
- [Official course repository](https://github.com/bahamas10/bash-course)
- [GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html)
- [Prompt reference](https://www.gnu.org/software/bash/manual/html_node/Controlling-the-Prompt.html)
- [Bash pitfalls](https://mywiki.wooledge.org/BashPitfalls)
- [ASCII table](https://www.ascii-code.com/)
- [ANSI escape reference](https://gist.github.com/ConnerWill/d4b6c776b509add763e17f9f113fd25b)
- [tput guide](https://www.linuxcommand.org/lc3_adv_tput.php)
- [BSD LSCOLORS reference](https://www.zintis.net/LSCOLORS.html)
