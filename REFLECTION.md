What I learned about Git for modeling workflows (3–5 sentences):

I learned to keep large data and generated outputs out of version control using .gitignore and to treat code/configs as the reproducible source. Branching and merging let me evolve ideas safely; resolving conflicts made me reason about intended behavior (e.g., keeping both refactor and model changes). I practiced recovering from mistakes using 'git checkout -- <file>' (older Git) and could use commit hashes if needed. This mirrors real modeling where results are regenerated from code and the history stays auditable.
