# Is a TTY

    ## What is TTY
        A TTY is a terminal interface - the mechanism that connects a user's input/output (keyboard + screen)
            to the operating system
        In practicaql terms a TTY is a text-based I/O device that programs read from (stdin) and write to (stdout)

    ## What a TTY does
        Accepts keyboard input
        Displays text output
        Interprets control characters(like Enter, Ctrl+C)
        Handles terminal control sequences (ANSI escapes, cursor movement, colors)

    ## Types of TTY 
        Virtual consoles
            /dev/tty1
            /dev/tty2
        Pseudo-terminals (PTYs)
            /dev/pts/0
            /dev/pts/1
        
    ## why ssh, docker and sudo care about TTYs

        ssh
            with TTY:
                - interactive shell
                - job control
                - (ctrl + c) and (ctrl + z) work
            without TTY
                - non-interactive mode
                - no terminal control
        
        docker
            needs TTY for interactive programs
            Flags
                -t  allocate a TTY
                -i  keep stdin open 
            ```bash
            docker run -it ubuntu bash
            ```
        sudo
            password entry is only allowed via TTY
            this prevents password stealing via pipes
            ```bash
            echo password | sudo ls     # fails
            sudo ls                     # works (TTY)

    ## Bash behaviour with vs without TTY
        with TTY (interactive)
            prompt shown (PS1)
            line editing (arrow keys, history)
            job control (ctrl+z, fg, bg)
            signals handled interactively
            ANSI colors enabled by default

        without TTY
            no prompt
            no job control 
            often disables colors
            output may be buffered
            intended for scripts and pipelines
