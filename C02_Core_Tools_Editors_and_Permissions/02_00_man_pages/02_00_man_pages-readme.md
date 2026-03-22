# Man Pages and Pagers in Bash

Man pages and pagers are essential tools for accessing documentation and navigating long output in the terminal.

---

    ## What is a Man Page?
        
        A **man page** (manual page) is the built-in documentation for commands, programs, and system interfaces.
        
        ```bash
        man ls
        ```
        
        * Displays detailed documentation for a command
        * Organized into sections (NAME, SYNOPSIS, DESCRIPTION, etc.)
        
        ---
        
    ## Man Page Sections
        
        Each man page belongs to a numbered section:
        
        | Section | Content               |
        | ------- | --------------------- |
        | 1       | User commands         |
        | 2       | System calls          |
        | 3       | Library functions     |
        | 4       | Special files         |
        | 5       | File formats          |
        | 6       | Games                 |
        | 7       | Miscellaneous         |
        | 8       | System administration |
        
        Example:
        
        ```bash
        man 5 passwd
        ```
        
        ---
        
    ## Navigating Man Pages
        
        Man pages are viewed through a **pager** (usually `less`).
        
        ### Basic Navigation
        
        | Key        | Action         |
        | ---------- | -------------- |
        | `j` / `k`  | down / up      |
        | `Space`    | next page      |
        | `b`        | previous page  |
        | `g`        | go to top      |
        | `G`        | go to bottom   |
        | `/pattern` | search forward |
        | `n`        | next match     |
        | `q`        | quit           |
        
        ---
        
    ## Searching Man Pages
        
        ### Search by keyword
        
        ```bash
        man -k keyword
        ```
        
        Example:
        
        ```bash
        man -k copy
        ```
        
        ---
        
        ### Search inside a man page
        
        ```bash
        /pattern
        ```
        
        ---
        
    ## What is a Pager?
        
        A **pager** is a program used to view text one screen at a time.
        
        Common pagers:
        
        * `less` (default)
        * `more`
        
        ---
        
    ## Using `less` Directly
        
        ```bash
        less file.txt
        ```
        
        Features:
        
        * Scroll large files efficiently
        * Search within content
        * Does not load entire file into memory
        
        ---
        
    ## Common `less` Commands
        
        | Key     | Action   |
        | ------- | -------- |
        | `Space` | forward  |
        | `b`     | backward |
        | `/text` | search   |
        | `q`     | quit     |
        
        ---
        
    ## Combining Commands with Pagers
        
        ```bash
        command | less
        ```
        
        Example:
        
        ```bash
        ps aux | less
        ```
        
        * Useful for large outputs
        * Allows scrolling and searching
        
        ---
        
    ## Environment Variables
        
        ### Set default pager
        
        ```bash
        export PAGER=less
        ```
        
        ### Man-specific pager
        
        ```bash
        export MANPAGER=less
        ```
        
        ---
        
    ## Useful Tips
        
        * Use `man` before searching online
        * Combine with `grep` or `/search` for faster navigation
        * Use `man -k` when you don’t know the exact command name
        
        ---
        
    ## Key Takeaways
        
        * `man` provides built-in documentation
        * Pagers (`less`) make large text navigable
        * Searching and navigation are essential for efficiency
        * Understanding man pages improves command-line proficiency
        
