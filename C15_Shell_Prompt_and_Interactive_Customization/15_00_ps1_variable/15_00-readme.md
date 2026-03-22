# Bash History Expansion

    ## Definition
        History expansion is a Bash feature that allows you to reuse, modify and re-execute
        previous commands using a special syntax, primarily based on ! character

    ## When
        Order (simplified):
            History expansion
            Parameter expansion
            Command substitution
            Arithmetic expansion
            Word splitting
            Filename expansion (globbing)
            Because it runs early, history expansion can change the command line itself before execution.
    
    # Enabling/Disabling
        ```bash
        set -o | grep histexpand        check status
        set +H                          disable 
        set -H                          enable 
       ```

    # Cheat Sheet
        Event Designators
        | Expansion   | Meaning                                    |
        | ----------- | ------------------------------------------ |
        | `!!`        | Last command                               |
        | `!n`        | Command number `n`                         |
        | `!-n`       | Command `n` lines back                     |
        | `!string`   | Most recent command starting with `string` |
        | `!?string?` | Most recent command containing `string`    |

        Word Designators
        | Designator | Meaning                                |
        | ---------- | -------------------------------------- |
        | `^`        | First argument                         |
        | `$`        | Last argument                          |
        | `*`        | All arguments                          |
        | `n`        | Argument number `n` (0 = command name) |
        | `x-y`      | Arguments `x` through `y`              |

        
        Modifiers
        | Modifier       | Effect                            |
        | -------------- | --------------------------------- |
        | `:p`           | Print expansion without executing |
        | `:s/old/new/`  | Substitute first occurrence       |
        | `:gs/old/new/` | Substitute all occurrences        |
        | `:h`           | Remove last pathname component    |
        | `:t`           | Keep only filename                |
        | `:r`           | Remove file extension             |
        | `:e`           | Keep only file extension          |
        

        ## Syntax
            event-designator : word-designator : modifier

                Example:
                    ```bash
                     echo one two three
                    ```
                    !!  event designator (previous command)
                    :   separator
                    $   word designator, "last word"

# PS1 Variable

    ## Definition
        PS1 is the primary prompt string
        It is the variable that defines what your command prompt looks like when you open a terminal

    ## Default
        On many systems the default looks like this
            ```bash
            \u@\h:\w\$
            \u - username
            \h - hostname
            \w - current working dir
            \$ - displays # if you are root or $ otherwise

    ## Color Codes Wrappers '\[' '\]'
        These are non-printing character wrappers
        They are critical for correct prompt rendering when your prompt includes colors or formatting

        Bash needs to calculate the visible length of your prompt to handle:
            line wrapping 
            cursor positioning
            backspacing
        The ANSI escape sequences (used for colors) are non-printing - they don't take up space on screen,
        but they do exist as characters in the string
        Without you can get behaviour like 
            cursor jumping
            broken wrapping
            editing glitches
        Example:
            PS1="\[\e[31m\]\u@\h:\w\$\[\e[0m\]"
                \[\e[31m\] - start red color (non-printing)
                u@\h:\w\$ - visible prompt content
                \[\e[0m\] - reset color
