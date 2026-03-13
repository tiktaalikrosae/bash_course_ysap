# TO BE UPDATED

    
    ## 07.00 SOURCING CODE
    
    	<Definition source>
    		In Bash source is a builtin command.
    		It means read and execute commands from a file in the current shell environment.
    		Implications:
    			No process fork
    			No envrionment isolation
    			Full access to-and modification of-the current shell state
    		Commonly used for:
    			Environment setup
    			Configuration files
    			Function libraries
    
            <Definition sourced script>
    		In Bash, a sourced script is a script that is executed in the current shell process,
    		not in a new subprocess.
    		Example:
    			source script.sh
    			OR
    			. script.sh
    	
    	<Sourced VS Executed Script>
    		Executed script:
    			./script.sh
    				bash starts a new subshell
    				the script runs in that subshell
    				!!!! changes to variables, working directory, or functions do not affect the parent shell
    
    		Sourced script: 
    			source script.sh
    			OR
    			. script.sh
    				NO subshell
    				runs inside the current shell
    		Common real-world uses of sourced scripts:
    			~/.bashrc
    			~/.bash_profile
    			~/.profile
    
    	<Example "if ! (return 2>/dev/null); then">
    		Check "./lib/greetings" for more context
    		"return" is only valid when a script is sourced or inside a function
    		"return" is illegal in a directly executed script	
    
    		Example: somescript.sh
    		<#!/usr/bin/env bash
    
    			greet() {
    				echo "hello $1"
    			}
    			
    			goodbye() {
    				echo "goodbye $1"
    			}
    			
    			if ! (return 2>/dev/null); then
    				greet dave
    				goodbye john
    			fi>
    
    		./somescript.sh
    			the script is executed directly
    			"return" is illegal in this script, condition exit code will be non-zero
    			non-zero exit code from "return" will be sent to "/dev/null"
    			the "!" negates the output so the output will be 0
    				greet dave && goodbye john will be executed
    
    		source somescript.sh
    			the script is sourced
    			"return" is legal
    			the "return" exit code is zero , it will be negated so the whole condition will 
    			evaluate to non-zero , condition fails the block is skipped. 
    
    ## 07.01 CURLIES VS PARENS
    	When modifying the function syntax tu use parens instead of curlies
    	the function will run in a subshell 
    		<Example>
    			<#!/usr/bin/env bash
    
    				greet() (
    					echo "hello $1"
    				)
    				
    				goodbye() (
    					echo "goodbye $1"
    				)
    
    	<Syntax curly vs parens>
    		Function:	
    			my_function () {...}  - will run in the current shell
    			my_function () (...)  - will run in a subshell
    		Function call:
    			{ my_function "parameter"; } - will run in the current shell
    			( my_function "parameter" ) - will run in the current subshell
    
    	<!!! Be Careful with curlies>
    		Even though 
    			"{ my_function "parameter"; } - will run in the current shell", adding the pipe will make the command run in a subshell
    			{ my_function "parameter" | <some_command> ;} - this will run in a subshell

    ## 07.02 RETURN VS OUTPUT
    	When running a command , the operating system (unix-like) operating systems , forks and execs
    	
    	<Important Exit Codes>
    		Be careful with exit codes in scripts, the exit code are storred in 8 bit integers (values 0-255).
    		A value greater than 255 will overflow
    		Example:
    			my_func () {
    				echo "YSAP"
    				return 300
    			}
    		when calling the function the exit code will be "44" not "300" 
    
    	<Command substitution>
    		We have the following bash script:
    			#!/usr/bin/env bash
    
    			my_func () {
    				echo 'this goes to stdout' >&1
    				echo 'this goes to stderr' >&2
    			}
    			
    			echo "command substitution captures only file descriptor 1"
    			var_func=$(my_func)
    			code_func=$?
    		The debugger:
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
    		Explanation(Short):
    			Command substitution captures only file descriptor 1 (stdout)
    			File descriptor 2 (stderr) is not captured unless explicitly redirected
    		Explanation(Process step by step):
    			Bash creates a pipe
    			Bash forks a subshell
    			In the subshell:
    				FD 1 (stdout) -> connected to the pipe
    				FD 2 (stderr) -> unchanged (still pointing to the terminal)
    			Bash executes my_func in the subshell
    				my_func
    				 ├─ fd 1 → pipe → captured into var_func
    				 └─ fd 2 → terminal → printed immediately
    

    ## 07.03 CHAPTER RECAP
    	!!! The explanation bellow is made on the script 03_better 
    	<Syntax associative arrays>
    		Declaration:
    			declare -A shells
    				creates an empty associative array named shells
    	<Reading line by line from file>
    		while IFS=: read -r name pass uid gid gecos home shell; do
    			IFS=: splits the line on :
    			read -r reads one line without interpreting backslashes
    				read exactly what is in the file do not interpret it , do not interpret "\" 
    			fields are assigned left-to-right to variables (name,pass,uid...)
    	<Populating associative arrays>
    		shells[$name]=$shell
    	<Add/update array entries>
    		shells["username"] = "login_shell"
    	<End of Loop / Input redirection>
    		done < /etc/passwd
