# Programs and Commands in Bash

In Bash, everything you execute in the terminal is a **command**. These commands can come from different sources, but they all follow the same execution model.

---

    ## What is a Command?
        
        A command is any instruction given to the shell to execute.
        
        ```bash
        ls -l
        echo "Hello"
        grep "pattern" file.txt
        ```
        
        ---
        
    ## Types of Commands
        
        Bash supports several types of commands:
        
        ---
        
    ## Builtin Commands
        
        * Executed directly by the shell
        * No new process is created
        * Faster than external programs
        
        Examples:
        
        ```bash 
        cd
        echo
        read
        exit
        ```
        
        Check if a command is builtin:
        
        ```bash 
        type cd
        ```
        
        ---
        
    ## External Programs
        
        * Executables located on the filesystem
        * Bash forks a new process to run them
        
        Examples:
        
        ```bash 
        ls
        grep
        cat
        ```
        
        Location lookup:
        
        ```bash 
        which ls
        ```
        
        ---
        
    ## Shell Functions
        
        * User-defined commands written in Bash
        
        ```bash 
        my_func() {
            echo "Hello from function"
        }
        ```
        
        * Stored in memory during the shell session
        * Can override builtins or external commands
        
        ---
        
    ## Aliases
        
        * Shortcuts for longer commands
        
        ```bash 
        alias ll='ls -l'
        ```
        
        * Expanded before execution
        * Not suitable for complex logic
        
        ---
        
    ## Command Lookup Order
        
        When you type a command, Bash resolves it in this order:
        
        1. Aliases
        2. Functions
        3. Builtins
        4. External programs (`$PATH`)
        
        Check resolution:
        
        ```bash 
        type command_name
        ```
        
        ---
        
    ## How Commands Are Executed
        
        For external programs:
        
        1. Bash searches `$PATH`
        2. Forks a new process
        3. Uses `exec` to replace the process with the program
        
        ---
        
    ## The `$PATH` Variable
        
        * Defines where Bash looks for executables
        
        ```bash 
        echo "$PATH"
        ```
        
        * Colon-separated list of directories
        
        Example:
        
        ```text 
        /usr/local/bin:/usr/bin:/bin
        ```
        
        ---
        
    ## Running Programs
        
        ### From `$PATH`
        
        ```bash 
        ls
        ```
        
        ### From current directory
        
        ```bash 
        ./script.sh
        ```
        
        ### With full path
        
        ```bash 
        /bin/ls
        ```
        
        ---
        
    ## Shebang (`#!`)
        
        Defines which interpreter runs a script:
        
        ```bash 
        #!/usr/bin/env bash
        ```
        
        * Must be the first line
        * Ensures correct shell is used
        
        ---
        
    ## Exit Status
        
        * Every command returns an exit code
        
        ```bash 
        echo $?
        ```
        
        * `0` -> success
        * non-zero -> failure
        
        ---
        
    ## Combining Commands
        
        ### Sequential
        
        ```bash 
        cmd1; cmd2
        ```
        
        ### Conditional
        
        ```bash 
        cmd1 && cmd2   # run if cmd1 succeeds
        cmd1 || cmd2   # run if cmd1 fails
        ```
        
        ---
        
    ## Subshells
        
        ```bash 
        ( command )
        ```
        
        * Runs in a separate process
        * Changes do not affect parent shell
        
        ---
        
    ## Key Takeaways
        
        * A command can be builtin, external, function, or alias
        * Bash resolves commands in a specific order
        * External programs require process creation (`fork + exec`)
        * `$PATH` determines where commands are found
        * Understanding command types is essential for debugging and scripting
        
