# Python-Ollama
fun project to demo ollama client running a modal locally

## Run Locally
- install ollama
- install modal. this project use `mistral`
- start ollama locally: `ollama serve`
- run python app: `uv run main.py`

## Ollama 
### Repos references:
- https://github.com/ollama/ollama
- https://github.com/ollama/ollama-python

### Docs: 
- https://docs.ollama.com/api/chat

### Modal: 
- `mistral`
- https://ollama.com/library/mistral:latest

commands:
- version: `ollama --version`
- install/run modal: `ollama run {MODAL_NAME}` -> `ollama run mistral`
- list all installed modals: `ollama list`
- start server for local use: `ollama serve`

# UV 

### Docs:
- https://docs.astral.sh/uv/guides/install-python/

### Commands:
- run app: `uv run main.py`
- check `uv` version: `uv --version`
- sync command: `uv sync`
  - syncs virtual env with the .toml dependencies:
- generate lock file manually: `uv lock`
- add dependency: `uv add {PACKAGE_NAME}`
- install specific python version: `uv python install *.*`

### Postman:
- http://localhost:11434
- collection example in root