# File Permissions in Bash

File permissions control **who can read, write, or execute** files and directories in Unix-like systems.

---

    ## Permission Types
        
        Each file has three types of permissions:
        
        | Symbol | Meaning |
        | ------ | ------- |
        | `r`    | read    |
        | `w`    | write   |
        | `x`    | execute |
        
        ---
        
    ## Permission Groups
        
        Permissions are assigned to three categories:
        
        | Group        | Description               |
        | ------------ | ------------------------- |
        | user (`u`)   | file owner                |
        | group (`g`)  | users in the file's group |
        | others (`o`) | everyone else             |
        
        ---
        
    ## Viewing Permissions
        
        ```bash
        ls -l
        ```
        
        Example:
        
        ```text
        -rwxr-xr-- 1 user group 123 Mar 22 file.sh
        ```
        
        Breakdown:
        
        ```text
        - rwx r-x r--
        | |   |   |
        | |   |   |_______________________________ others
        | |   |___________________________________ group
        | |_______________________________________ user
        |_________________________________________ file type
        ```
        
        ---
        
    ## File Types
        
        | Symbol | Type          |
        | ------ | ------------- |
        | `-`    | regular file  |
        | `d`    | directory     |
        | `l`    | symbolic link |
        
        ---
        
    ## Numeric (Octal) Permissions
        
        Each permission has a numeric value:
        
        | Permission | Value |
        | ---------- | ----- |
        | r          | 4     |
        | w          | 2     |
        | x          | 1     |
        
        Add them together:
        
        | Example     | Meaning |
        | ----------- | ------- |
        | 7 (`4+2+1`) | rwx     |
        | 5 (`4+0+1`) | r-x     |
        | 4 (`4+0+0`) | r--     |
        
        ---
        
    ## Changing Permissions with `chmod`
        
        ### Numeric mode
        
        ```bash
        chmod 755 file.sh
        ```
        
        * user: rwx (7)
        * group: r-x (5)
        * others: r-x (5)
        
        ---
        
    ### Symbolic mode
        
        ```bash
        chmod u+x file.sh
        chmod g-w file.sh
        chmod o=r file.sh
        ```
        
        ---
        
    ## Common Permission Sets
        
        | Mode | Meaning                   |
        | ---- | ------------------------- |
        | 644  | rw-r--r-- (regular files) |
        | 755  | rwxr-xr-x (executables)   |
        | 700  | rwx------ (private files) |
        
        ---
        
    ## Directories vs Files
        
        ### Files
        
        * `r`  read contents
        * `w`  modify contents
        * `x`  execute file
        
        ### Directories
        
        * `r` list contents
        * `w` create/delete files
        * `x` enter (`cd`)
        
        ---
        
    ## Changing Ownership
        
        ```bash
        chown user:group file.txt
        ```
        
        Example:
        
        ```bash
        chown alice:developers script.sh
        ```
        
        ---
        
    ## Default Permissions (`umask`)
        
        * Controls default permission creation
        
        ```bash
        umask
        ```
        
        Example:
        
        ```text
        022
        ```
        
        Result:
        
        * files 644
        * directories 755
        
        ---
        
    ## Special Permissions (Advanced)
        
        | Bit    | Name         | Effect                           |
        | ------ | ------------ | -------------------------------- |
        | SUID   | set user ID  | run as file owner                |
        | SGID   | set group ID | run as group / inherit group     |
        | Sticky | sticky bit   | restrict deletion (e.g., `/tmp`) |
        
        Example:
        
        ```bash
        chmod +t /tmp
        ```
        
        ---
        
    ## Key Takeaways
        
        * Permissions define access control for files and directories
        * Use `ls -l` to inspect permissions
        * Modify with `chmod`, `chown`
        * Numeric (octal) and symbolic modes are interchangeable
        * Directories interpret permissions differently than files
        
