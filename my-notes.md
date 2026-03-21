# Chapter 1 Shell Fundamentals and File Navigation

    ## Builtin Commands
        
	    For bash "buildin" commands, we need to use help not man
	    	$ help type

	    Type command will show us what type of command the shell will execute
	    	$ type -y ls
	    	ls is alliased to 'ls --color=auto'
	    	ls is /bin/ls 

	    Which command will only show you the external command
	    Will show the path of the executable that will run
		$ which ls
		/bin/ls

# Chapter 2 Core Tools, Editors and Permissions

    ## Quoting Expansion

		Double quote your expansion
		Why? Because it will retain your original data in its original format

		foo='hello    world'
		echo $foo
		hello world
		echo "$foo"
		hello    world

    ## Storing commands in a variable

		Storing a command in a variable
		Why? You want that calling a command in a script , create a call button
			,create a switch for the command

		<Syntax>
		foo_var=`uname -a`
			# `` - the backticks or the gravemarks
		echo "$foo_var"
		OR
		foo_var=$(<COMMAND>)
			# stay away from the gravemarks

    ## Help command
    Displays information on the builtin commands
		You can run help on '[['
		help '[['

    ## Param Expansion
		$@ will expand to all the arguments given to a script

# Chapter 3 Control Flow and User Interaction 
    ## Shell Builtins: true and false
        true is a shell builtin command
            ```bash
            $ true
            $ echo $?
            # returns 0 (success)
            ```
        false is also a shell builtin command
            ```bash
            $ false
            $ echo $?
            # returns non-zero (failure)
            ```
        These are commonly used in conditionals and loops to control execution flow.
        
        ## Arithmetic Evaluation in Bash
        (( <arithmetic expression> )) is used for integer arithmetic evaluation
        ((<math syntax>)) is equivalent syntax
        There is no need to use $ for variable expansion inside (( ))
            ```bash
            (( x = y + 5 ))
            ```
    
    ## Behavior of read (Line-by-Line Input)
        read processes input one line at a time
        A single read call reads only one line
            ```bash
            $ cat /usr/share/dict/words | ./readinput
            # it will only print the first line of the words file
            ```
        To process all lines you must use a loop
            ```bash
            while read line; do
                ...
            done
            ```
    
    ## The Null Command :
        : is a shell builtin that does nothing and always returns success
            ```bash
            $ help :
            # No effect; the command does nothing. A zero exit code is returned.
            ```
        It is often used as a placeholder or for infinite loops
            ```bash
            while :; do
                ...
            done
            ```
    
    ## Performance Note: read vs cat
        Processing files with read -r line by line is significantly slower than using tools like cat
        This is because read runs in the shell while cat is a compiled program optimized for I/O
    
    ## Special Variables and Arithmetic Syntax
        (( )) is used for math expressions and commonly appears in C-style loops
        $# is the number of given arguments
        $@ is the array of arguments
        
    ## return vs exit
        return can only be used inside functions
        exit terminates the entire script and can be used anywhere
        
    ## Variable Scope in Functions
        Variables inside functions are global by default
            ```bash
            function foo {
                variable=$1
            }
            ```
        In this example variable exists after the function returns and may overwrite other variables
        
        Using local restricts the variable to the function scope
            ```bash
            function foo {
                local variable=$1
            }
            ```
        This ensures the variable only exists inside the function and prevents side effects

----------------------------------------------------------------------------------------------------------------------
# Chapter 4 Advanced Bash Constructs
----------------------------------------------------------------------------------------------------------------------
## Array Expansion Syntax
	The syntax $array is equivalent to ${array}
	${array} is preferred as it makes element referencing clearer and less error-prone
		${array[0]}
		${array[1]}
		${array[2]}
		...

## Array Expansion: * vs @
	${array[*]}
		when used in a loop, this expands to a single string containing all array elements
		the elements are joined together into one word

	${array[@]}
		when used in a loop, this expands to each element individually
		each element is treated as a separate word

## Array Declaration and Initialization
	declare -a array=(...)
		when you write array=(...) bash automatically recognizes it as an array
		using the builtin declare makes the intent explicit and can set attributes

	It is also valid to declare first and initialize later
		declare -a array
		...
		array=(foo bar baz)

## Inspecting Arrays and Length
	# array declaration / inspection
	declare -p some_array
	this command displays the attributes and values of the variable
	Example:
		declare -a array='([0]="foo" [1]="bar" [2]="baz")'

	# array length, number of elements (recommended form)
	echo "${#array[@]}"

	# array length, number of elements (stringified form)
	echo "${#array[*]}"

## Associative Arrays (Key-Value)
	# associative array declaration
	declare -A array
	array[foo]=val

	# iterating over the values
	"${array[@]}"
		iterates over individual elements

	"${array[*]}"
		iterates over the stringified version of the elements

	# iterating over the keys
	"${!array[@]}"

	# accessing values via key
	"${array[$key]}"

## Important: Behavior of ${array[*]} and IFS
	${array[*]}
		this expands the array into a single string
		the elements are concatenated using the FIRST character of IFS

	Example:
		array=(foo bar baz)
		IFS=hello   # first character is "h"
		then
		${array[*]} = foohbarhbaz

## Important: Arithmetic with Non-Numeric Variables
	If an arithmetic expression cannot parse variables as numbers, they are treated as zero

	Example:
		a=somestring
		b=some_other_string
		$(( a + b ))   # evaluates to (0 + 0)

## Important: Explicit Base Specification
	You can explicitly tell bash how to interpret the digits of a number

	$(( 10#$a ))
		this forces bash to treat variable a as base 10

	Examples:
		$(( 2#1011 ))      # binary -> 11
		$(( 8#17 ))        # octal -> 15
		$(( 16#ff ))       # hexadecimal -> 255
		$(( 36#z ))        # base36 -> 35

----------------------------------------------------------------------------------------------------------------------
# Chapter 6 Arguments Pipelines and Execution Timing 
----------------------------------------------------------------------------------------------------------------------
## Debugging with bash -x (Execution Trace)
	$ bash -x myscript.sh
		"-x" flag works as a debugger
			expands variables, command substitution, and arithmetic expressions
			prints the resulting command after expansion
			executes the commands

	It can also be enabled inside the script with the same effect
		#!/usr/bin/env bash
		set -x
		echo something
		set +x
		....

	In the example above, we use "-x" and "+x" to enable and disable debugging for specific sections

## Customizing Debug Output with PS4
	You can modify the PS4 variable to change the debug prefix shown in bash -x output

	Example:
		$ bash -x 00-simple-script
			+ first_name=dave
			+ last_name=cash
			+ full_name='dave cash'
			+ [[ dave == dave ]]
			+ echo 'oh hey , it'\''s dave'
			oh hey , it's dave
			+ echo 'Hello dave cash!'
			Hello dave cash!

		$ PS4='hello: ' bash -x 00-simple-script
			hello: first_name=dave
			hello: last_name=cash
			hello: full_name='dave cash'
			hello: [[ dave == dave ]]
			hello: echo 'oh hey , it'\''s dave'
			oh hey , it's dave
			hello: echo 'Hello dave cash!'
			Hello dave cash!

	Idea:
		You can use user input or environment configuration to decide at runtime whether debugging should be enabled

## Syntax Checking with bash -n
	$ bash -n 01-syntax-error
		"-n" flag performs a syntax check only
			it reads the script
			parses it according to bash grammar
			reports syntax errors
			skips execution entirely

## Strict Mode: Undefined Variables with bash -u
	$ bash -u 02-undefined
		"-u" flag makes bash treat any reference to an unset variable as an error
			the script immediately aborts execution

## Pipeline Exit Status (PIPESTATUS)
	"PIPESTATUS" is a special array variable that captures the exit status of each command
	in the most recently executed pipeline

	Example:
		$ cmd1 | cmd2 | cmd3
		$ echo "${PIPESTATUS[@]}"
		exitcode_cmd1 exitcode_cmd2 exitcode_cmd3

		$ echo "${PIPESTATUS[0]}"
		exitcode_cmd1

## Timing Commands with time
	The "time" command reports how long a command takes to run using three measurements

	Example:
		$ time ls
		real    0m2.431s
		user    0m1.892s
		sys     0m0.476s

		real - the actual elapsed time
			what a human with a stopwatch would measure

		user - time spent executing your program's code in user space
			includes CPU time across all cores
			Example:
				2 CPU cores used for 1 second
				user = 2s , real = 1s

		sys - system CPU time
			time spent executing kernel code on behalf of your program
			file I/O
			memory allocation
			process creation
			system calls

----------------------------------------------------------------------------------------------------------------------
# Chapter 7 Code Organization and Execution Context
----------------------------------------------------------------------------------------------------------------------

## source (Builtin Command)
	source is a bash builtin command
	it reads and executes commands from a file in the current shell environment

	Implications:
		no process fork
		no environment isolation
		full access to and modification of the current shell state

	Common use cases:
		environment setup
		configuration files
		function libraries

## Sourced Script Definition
	A sourced script is executed in the current shell process, not in a new subprocess

	Example:
		source script.sh
		OR
		. script.sh

## Sourced vs Executed Script
	Executed script:
		./script.sh
			bash starts a new subshell
			the script runs in that subshell
			changes to variables, working directory, or functions do NOT affect the parent shell

	Sourced script:
		source script.sh
		OR
		. script.sh
			NO subshell is created
			the script runs inside the current shell

	Common real-world sourced scripts:
		~/.bashrc
		~/.bash_profile
		~/.profile

## Detecting if a Script is Sourced
	"return" is only valid when a script is sourced or inside a function
	"return" is illegal in a directly executed script

	Example: somescript.sh
		#!/usr/bin/env bash

		greet() {
			echo "hello $1"
		}

		goodbye() {
			echo "goodbye $1"
		}

		if ! (return 2>/dev/null); then
			greet dave
			goodbye john
		fi

	./somescript.sh
		the script is executed directly
		"return" is illegal → exit code is non-zero
		error output is redirected to /dev/null
		"!" negates the result → condition becomes true
			greet dave && goodbye john will be executed

	source somescript.sh
		the script is sourced
		"return" is valid and returns 0
		"!" negates the result → condition becomes non-zero
		the condition fails → block is skipped

## Functions: Curly Braces vs Parentheses (Subshells)
	Using parentheses instead of curlies causes the function to run in a subshell

	Example:
		#!/usr/bin/env bash

		greet() (
			echo "hello $1"
		)

		goodbye() (
			echo "goodbye $1"
		)

## Syntax: Curly vs Parentheses
	Function definition:
		my_function () { ... }   → runs in the current shell
		my_function () ( ... )   → runs in a subshell

	Function call:
		{ my_function "parameter"; }   → runs in the current shell
		( my_function "parameter" )    → runs in a subshell

## Subshell Pitfall with Pipes
	Even if using curlies (current shell), adding a pipe forces execution in a subshell

	Example:
		{ my_function "parameter" | some_command; }
		this runs in a subshell due to the pipeline

## Return vs Output and Process Model
	When running a command, the OS (Unix-like) performs fork and exec

## Exit Codes (Important)
	Exit codes are stored in 8-bit integers (range 0–255)
	values greater than 255 overflow

	Example:
		my_func () {
			echo "YSAP"
			return 300
		}

		actual exit code will be 44 (300 mod 256), not 300

## Command Substitution and File Descriptors
	Example script:
		#!/usr/bin/env bash

		my_func () {
			echo 'this goes to stdout' >&1
			echo 'this goes to stderr' >&2
		}

		echo "command substitution captures only file descriptor 1"
		var_func=$(my_func)
		code_func=$?

	Debug output:
		+ echo 'command substitution captures only file descriptor 1'
		command substitution captures only file descriptor 1
		++ my_func
		++ echo 'this goes to stdout'
		++ echo 'this goes to stderr'
		this goes to stderr
		+ var_func='this goes to stdout'
		+ code_func=0
		+ echo 'output=this goes to stdout, code=0'
		output=this goes to stdout, code=0

	Explanation (short):
		command substitution captures only file descriptor 1 (stdout)
		file descriptor 2 (stderr) is not captured unless redirected

	Explanation (step-by-step):
		bash creates a pipe
		bash forks a subshell

		in the subshell:
			fd 1 (stdout) -> connected to the pipe
			fd 2 (stderr) -> still points to the terminal

		bash executes my_func

			my_func
			 |- fd 1 -> pipe -> captured into var_func
			 |_ fd 2 -> terminal -> printed immediately

## Chapter Recap (Script 03_better)
	Syntax: associative arrays
		declaration:
			declare -A shells
			creates an empty associative array named shells

	Reading line by line from file:
		while IFS=: read -r name pass uid gid gecos home shell; do
			IFS=: splits the line on :
			read -r reads one line without interpreting backslashes
			fields are assigned left-to-right to variables (name, pass, uid, ...)

	Populating associative arrays:
		shells[$name]=$shell

	Adding / updating entries:
		shells["username"]="login_shell"

	End of loop with input redirection:
		done < /etc/passwd


----------------------------------------------------------------------------------------------------------------------
# Chapter 8 Parameter and Array Expansion 
----------------------------------------------------------------------------------------------------------------------

## Parameter Expansion: Case Modification
	Syntax caveat (see script "00_intro_param-expansion")

	Example:
		variable="some.string"

		echo ${variable^s}
		Some.string
			the above capitalizes the first character ONLY IF it matches "s"

		echo ${variable^n}
		some.string
			if the first character does not match the pattern, nothing happens

		echo ${variable^^[sm]}
		SoMe.String
			^^ applies capitalization globally based on the pattern
			[sm] means every occurrence of 's' or 'm' is capitalized

## Parameter Expansion: Pattern Replacement
	Bash manual syntax:
		${parameter/pattern/string}
		${parameter/#pattern/string}
		${parameter/%pattern/string}

	Example:
		variable=samestring

		${variable/.../...}
			operates on the value of the variable
			produces a new string
			does NOT modify the original variable

	Patterns:
		${variable/pattern/replacement}
			replaces the first match

		${variable//pattern/replacement}
			replaces all matches

		${variable/#pattern/replacement}
			replaces the prefix (only if pattern matches at the start)

		${variable/%pattern/replacement}
			replaces the suffix (only if pattern matches at the end)

## Array Expansion (Quoting is Critical)
	This topic was already covered but is important not to forget
	always QUOTE your expansions when working with arrays

	Looping over array elements:
		syntax: "${arr[@]}"

		Example:
			arr=(foo bar baz)
			printf '%s\n' "${arr[@]}"
				foo
				bar
				baz

	Stringifying an array:
		syntax: "${arr[*]}"

		Example:
			arr=(foo bar baz)
			(IFS=_; echo "${arr[*]}")
				foo_bar_baz
			${arr[*]} joins elements into a single string using the first character of IFS

----------------------------------------------------------------------------------------------------------------------
# Chapter 9 Pattern Matching and Globbing
----------------------------------------------------------------------------------------------------------------------

## Basic Globbing Patterns
	Basic pattern expansion examples:

	*       matches any string (including empty)
	?       matches exactly one character
	[abc]   matches one character from the set (a, b, or c)
	[a-z]   matches any character in the given range
	[^a-z]  matches any character NOT in the range (negated set)

## History Expansion (set -H)
	"set -H" enables history expansion
	it scans each command line for "!" and replaces it with content from command history

	Example:
		echo hello
		echo !$
			will expand to: echo hello
			because !$ means "the last argument of the previous command"

	Common history expansions:
		!!       entire previous command
		!$       last argument of the previous command
		!^       first argument of the previous command
		!n       command number n
		!string  last command starting with "string"

## Globbing Options (shopt)
	globstar
		enables ** for recursive directory matching

	nullglob
		unmatched patterns expand to nothing (instead of remaining literal)

	dotglob
		includes dotfiles (hidden files) in glob matches

## Extended Globbing (extglob)
	"shopt -s extglob" enables extended globbing patterns
	adds operators beyond "*", "?", and "[]"

	?(pat)   matches zero or one occurrence of pattern
	*(pat)   matches zero or more occurrences
	+(pat)   matches one or more occurrences
	@(pat)   matches exactly one occurrence
	!(pat)   matches anything except the pattern


----------------------------------------------------------------------------------------------------------------------
# Chapter 10 Brace Expansion and Sequence Generation
----------------------------------------------------------------------------------------------------------------------

## Braces and Globbing
	Important Concepts
		Braces expansion just looks at the strings.
			It does not check the file system; it simply generates patterns.
			Example: echo {a,b,c}  outputs: a b c
		
		Globbing and wildcards do actually look at the underlying file system.
			Examples:
				* matches any string of characters in file names
				? matches a single character
				[abc] matches any one character listed (a, b, or c)
			Globbing requires actual files or directories to match.


----------------------------------------------------------------------------------------------------------------------
# Chapter 11 Formatting Dates and Regular Expression 
----------------------------------------------------------------------------------------------------------------------

## Understanding printf
	Important Concepts
		Numeric formats in bash
			Decimal (Base 10)
				No Prefix
				Digits: 0-9

			Octal (Base 8)
				Prefix 0
				Digits: 0-7

			Hexadecimal (Base 16)
				Prefix 0x or 0X
				Digits: 0-9, a-f, A-F

	Force Base Syntax
		Syntax: base#number
		Examples:
			printf '%d\n' $((10#08))   	# decimal 8
			printf '%d\n' $((8#10))    	# octal 10 -> decimal 8
			printf '%d\n' $((16#ff))   	# hex ff -> 255
			OR
			printf '%d\n' 255		# decimal
			printf '%o\n' 255		# octal
			printf '%x\n' 255		# hexadecimal lowercase
			printf '%X\n' 255		# hexadecimal uppercase

	%b in printf
		%b does not print hex numbers
			It prints raw bytes
		Common escape sequences expanded by %b
			\n 	newline
			\t	tab
			\r	carriage return
			\a	bell
			\b 	backspace
			\\	backslash

	Single Quotes vs Double Quotes	
		Single quotes '...'
			No expansion; literal content
			What you see is what you get

		Double quotes "..." expands
			$variables
			$(command substitution)
			$((arithmetic))
			Backslash escapes like \", \\, \$

## Date Formatting
	Date Format
		Check Manpage of strftime
			$ man strftime

	Interesting Shell Variables
		$SECONDS - number of seconds the shell has been running 
		$EPOCHSECONDS - number of seconds since Unix epoch
		$EPOCHREALTIME - seconds since Unix epoch with microsecond precision

	printf Parameters
		printf 'The date is %(%Y/%m/%d %H:%M:%S)T name=%s\n' -1 mada
			-1 substitutes for current time
			For %T conversion:
				Non-negative values -> explicit epoch seconds
				Negative values -> current time

## Regular Expressions
	BASH_REMATCH variable
		Records which part of the string matched the pattern
		BASH_REMATCH[0] - entire regex match
		BASH_REMATCH[1] - text matched by the 1st parenthesized group
		BASH_REMATCH[2] - text matched by the 2nd parenthesized group

## Brackets vs. Test
	Test and '['
		Test or '[' is a shell builtin
			type -a test
				test is a shell builtin
				test is /bin/test
			type -a '['
				[ is a shell builtin
				[ is /bin/[

		Example
			/bin/[ -f /etc/passwd ]
			echo $?
			0
		Note: When using '[', quote your expansions because it is executed as a program.

	[[ Keyword
		[[ is a shell keyword
			You do not need to quote expansions
			Processed as a keyword, not as an external program

	Differences between '[' and '[['
		With '[', quote expansions to avoid errors
		With '[[', quoting is optional
		[[ allows things that would fail with '['


----------------------------------------------------------------------------------------------------------------------
# Chapter 13 Signals and Inter-Process Communication 
----------------------------------------------------------------------------------------------------------------------

## Trap Signals
	What is a Signal
		A signal is a small message indicating that "something happened."
		It carries minimal data, usually just an identifier like SIGINT, SIGTERM, etc.
		Signals are commonly used to: 
			Stop or kill a program
			Interrupt a program (e.g., pressing Ctrl+C)
			Notify a process of errors or system events
			Tell a process to reload configuration or clean up
		Examples:
			SIGINT		Interrupt (Ctrl+C)
			SIGTERM		Request graceful termination
			SIGKILL		Force kill (cannot be ignored)
			SIGALRM		Timer expired
		When a signal arrives, a process can:
			1. Terminate immediately (default for many signals)
			2. Ignore the signal (some signals)
			3. Handle the signal with a custom function (signal handler)

	What are Shell Hooks
		Shell hooks allow executing commands when specific events happen in the shell.
		Examples include DEBUG, EXIT, and user-defined traps.

	What Trap Does
		Trap tells the shell:
			"When a specific signal or event occurs, execute this command."
		Syntax:
			trap 'COMMAND' SIGNAL [SIGNAL ...]

	Exit Pseudo-Signal
		Exit is NOT a Unix signal like SIGINT or SIGTERM.
		It is a Bash pseudo-signal that fires whenever the shell is about to exit:
			Script reaches the end
			exit command is called
			an error causes termination
			a signal like SIGTERM kills the script

	Debug Pseudo-Signal
		Debug is a pseudo-signal that triggers a hook:
			If a DEBUG trap is set, it executes before every simple command

	Useful Commands
		help trap
			Check the trap builtin documentation
		trap -l
			List all available trap signals

	SIGINFO
		By default, SIGINFO causes the process (or shell) to print a brief status report and continue running.
		Note: Not all systems support SIGINFO (e.g., macOS uses Ctrl+T).

## Named Pipes
	Pipes Overview
		Pipes connect processes so the output of one command becomes the input of another.
		Each side of a pipe runs in a subshell.

	Creating a Pipe
		mkfifo <pipe_name>
			Creates a named pipe (FIFO).

	Pipe Syntax
		You can run programs in the background by adding & at the end:
			script &

	exec Command
		The 'exec' command replaces the current shell process with a new command process.
		Unlike normal commands that create a new process, 'exec' transforms the existing process.
		'Exec' can also manipulate file descriptors:
			exec {fd}>file		# open file for writing
			exec {fd}<file		# open file for reading
			exec {fd}<>file	# read/write
			exec {fd}>&1		# duplicate FD (stdout)
			exec {fd}>&0		# duplicate FD (stdin)
			exec {fd}>&-		# close FD

	vi vs cat
		cat just dumps bytes
		vi interprets control characters
		Examples:
			cat readme.md
				Displays raw bytes; terminal interprets UTF-8 characters
			vi readme.md
				May show unreadable byte strings
			vim + "set encoding=utf-8" readme.md
				Ensures proper UTF-8 interpretation


----------------------------------------------------------------------------------------------------------------------
# Chapter 14 Terminal Control and TTY Awarness 
----------------------------------------------------------------------------------------------------------------------

## Color Output
	ANSI Escape Characters
		In Bash, the sequence \e is not interpreted during normal variable assignment 
			or inside double quotes.
			Examples:
				variable=\e      # becomes literal "e"
				variable="\e"    # becomes literal "\e"

		Bash will only translate escape sequences when using ANSI-C quoting:
			variable=$'\e'   # correctly interpreted as escape character
