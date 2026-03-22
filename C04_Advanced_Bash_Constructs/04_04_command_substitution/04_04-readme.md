# Command substitution 
    
    ## Definition
    Command substitution allows the stdout of a command to be used as a value inside another command or assigned to a variable.

    
    ## Forms:
    
    | Syntax          | Subshell | Captures stdout | Variable changes persist |
    | --------------- | -------- | --------------- | ------------------------ |
    | `$(command)`    | yes      | yes             | no                       |
    | `${ command; }` | no       | yes             | yes                      |
    | `command`       | yes      | yes             | no                       |

