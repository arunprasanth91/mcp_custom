UV - for package management - It is written in Rust resolves dependencies in parallel, maintains shared global cache across entire 
system - due to which it doesn't redownload and rebuild the dependencies.

uv run fastmcp dev inspector server.py # debug