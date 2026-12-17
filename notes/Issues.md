"""
(.venv) swagatpatra@Unknown_b2:85:d8:19:99:a7 PYTHON % uv --version     
uv 0.13.12 (093e301bd 2026-12-01 aarch64-apple-darwin)
(.venv) swagatpatra@Unknown_b2:85:d8:19:99:a7 PYTHON % uv add "langchain[openai]"
error: No `pyproject.toml` found in current directory or any parent directory
"""
cd  python-basics
uv pip install "langchain[openai]"
reason : missing toml


To create a pyproject.toml file in your current folder, run uv init --bare in your terminal

"""
Deserializing unregistered type __main__.WeatherResponse from checkpoint. This will be blocked in a future version. Set LANGGRAPH_STRICT_MSGPACK=true to block now, or add to allowed_msgpack_modules to allow explicitly: [('__main__', 'WeatherResponse')]
"""


uv add langchain-community -> if doesnt work because of toml, use
uv pip install langchain-community
uv pip install faiss-cpu