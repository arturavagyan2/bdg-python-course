# ## R · Run the right Python · 8 min
# **Goal:** Retrieve interpreter/dependency evidence before debugging program code.

# Run the supplied cell in your selected class kernel. Record its executable and whether it is an environment. In a terminal do the same using your lesson-13 environment. If the paths differ, explain why this is possible. No packages are needed for today’s calculator.

# **Check:** Record real paths; an environment reports True. Do not invent an expected machine-specific path.

# **Extra (optional):** Open a new terminal and predict its path.
import sys
print(sys.executable)
print(sys.prefix != sys.base_prefix)
