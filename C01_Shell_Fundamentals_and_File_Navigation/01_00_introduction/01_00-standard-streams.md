# Standard Streams in Bash

Standard streams are fundamental to how programs communicate in Unix-like systems. Every process is automatically provided with three data streams:

---

    ## Overview
        
        | Stream | File Descriptor | Purpose            |
        | ------ | --------------- | ------------------ |
        | stdin  | 0               | Input to a program |
        | stdout | 1               | Normal output      |
        | stderr | 2               | Error output       |
        
        ---
        
    ## Standard Input (stdin)
        
        * Default source: keyboard
        * Can be redirected from a file or another command
        
        ```bash
        command < file.txt
        ```
        
        Example:
        
        ```bash
        sort < file.txt
        ```
        
        ---
        
    ## Standard Output (stdout)
        
        * Default destination: terminal
        * Used for normal program output
        
        ```bash
        command > file.txt
        ```
        
        Example:
        
        ```bash
        echo "Hello" > output.txt
        ```
        
        * Overwrites file (`>`)
        * Append instead:
        
        ```bash
        command >> file.txt
        ```
        
        ---
        
    ## Standard Error (stderr)
        
        * Used for error messages
        * Separate from stdout
        
        ```bash
        command 2> error.log
        ```
        
        Example:
        
        ```bash
        ls nonexistent_file 2> error.log
        ```
        
        ---
        
    ## Redirecting Both stdout and stderr
        
        ```bash
        command > output.log 2>&1
        ```
        
        * `2>&1` -> redirect stderr to wherever stdout is going
        
        Shortcut (Bash):
        
        ```bash
        command &> output.log
        ```
        
        ---
        
    ## Pipes (`|`)
        
        * Connect stdout of one command to stdin of another
        
        ```bash
        command1 | command2
        ```
        
        Example:
        
        ```bash
        cat file.txt | grep "hello"
        ```
        
        (!!!) Pipes only pass **stdout**, not stderr
        
        To include stderr:
        
        ```bash
        command1 2>&1 | command2
        ```
        
        ---
        
    ## Discarding Output
        
        ```bash
        command > /dev/null        # discard stdout
        command 2> /dev/null      # discard stderr
        command &> /dev/null      # discard both
        ```
        
        ---
        
    ## File Descriptor Basics
        
        * `0` -> stdin
        * `1` -> stdout
        * `2` -> stderr
        
        You can explicitly reference them:
        
        ```bash
        command 1> out.log 2> err.log
        ```
        
        ---
        
    ## Practical Example
        
        ```bash
        #!/usr/bin/env bash
        
        echo "this is stdout"
        echo "this is stderr" >&2
        ```
        
        Run:
        
        ```bash
        ./script.sh > out.log 2> err.log
        ```
        
        Result:
        
        * `out.log` -> contains stdout
        * `err.log` -> contains stderr
        
        ---
        
    ## Key Takeaways
        
        * Every process has 3 standard streams
        * stdout and stderr are separate for better control
        * Redirection and pipes are core to shell scripting
        * Understanding streams is essential for debugging and composing commands
        
        ---
        
    ## Mental Model
        
        Think of a program as:
        
        ```text
        stdin -> [ program ] -> stdout
                             -> stderr
        ```
        
        * stdin feeds data in
        * stdout carries normal results
        * stderr carries errors independently
        
