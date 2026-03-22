# -- Argument Delimiter 
    
    ## Definition 
    -- tells a command to stop parsing options. 
    Everything after is treated as a positional argument, even if it starts with -

    ## Basic Syntax
    command [options] -- [arguments]

    ## Common Use Cases
    1. Filename starting with -
    rm -- -file.txt
    ls -- -mydir

    2. Prevent misinterpreting input as flags
    grep -- '-pattern' file.txt

    3. Forward arguments safely
    cmd -- "$@"

    4. with set (reset positional parameters)
    set -- arg1 arg2
    # $1=arg1, $2=arg2
     
