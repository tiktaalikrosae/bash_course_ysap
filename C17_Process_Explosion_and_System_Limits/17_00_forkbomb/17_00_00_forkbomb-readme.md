# An Short explanation of the recursive bombs

    ## 17_00_00-step-bomb
        ```bash
        :(){ :|:& }; :
        ```
    
        :               function name
        (){ ... }       function definition
        { : | : }       function body
        ;               end of def
        :               function call (DO NOT EXECUTE) 


    ## 17_00_01-unminify-bomb
        ```bash
        ...
        if (( num == 2)); then      # this block
        return 0                    # is a kill switch
        ...                 
        ```
        
    Execution tree
         0
       /   \
      1     1
     / \   / \
    2   2 2   2
