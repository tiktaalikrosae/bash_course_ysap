# Terminal and Finder

	## Terminal
	The terminal is a command-line interface (CLI) application where you interact with the system by
	typing commands

	The terminal works like a REPL
		Read
		Eval
		Print
		Loop
	Example:
	$ echo hello
	hello
	Process:
	1. Read -> echo hello
	2. Evaluate -> run echo
	3. Print -> hello
	4. Loop -> wait for the next command

	The terminal is the program
	
	Bash is reading, waiting for the input

	## Finder
	Finder is the graphical file manager in macOS

	
	## Quick comparisson
	| Feature       | Terminal                     | Finder            |
	| ------------- | ---------------------------- | ----------------- |
	| Interface     | Text / command line          | Graphical         |
	| Interaction   | Commands                     | Mouse + windows   |
	| Power         | Very powerful for automation | Easy for browsing |
	| Typical users | Developers / sysadmins       | All users         |


	## Terminal vs Shell vs TTY
	A terminal is simply a program that displays a text interface and sends your keystrokes to 
	another program
		Examples:
		Terminal
		GNOME Terminal
		iTerm2
	
	Responsabilities:
		draw the window
		display text output
		send keyboard input
		support colors, cursor movements etc.

	## Shell (The Command Interpreter)
	The shell is the program that actually reads commands and executes them
		Examples:
		bash
		zsh
		fish
	
	Responsabilities:
		parse commands
		run programs
		manage pipes and redirects
		run scripts
		maintain environment variables
	
	Process:
		$ ls -l

		1. terminal sends text to shell	
		2. shell parses ls -l
		3. shell starts ls program
		4. output is sent back to terminal for display

	## TTY (The communication device)
	A TTY is the system interface that connects the shell to the terminal.
	TTY originally meant teletypewriter, from early computers.

	In modern systems it represents a terminal device such as:
	/dev/tty
	/dev/pts/0
	/dev/pts/1

	## Architecture
	
	You (Keyboard) -> Terminal Program -> TTY Device (/dev/pts/X) -> Shell (bash/zsh) -> Programs (ls,grep etc)
	-> Output back through the same chain
