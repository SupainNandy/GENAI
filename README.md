# GENAI

Small generative-AI experiments built with Python, LangChain, Streamlit, Groq, and Hugging Face. The repository currently includes two browser-based apps, command-line examples, and an embedding example.

## Projects

| Project | What it does | Browser app | Command-line example |
| --- | --- | --- | --- |
| **Persona AI** | Chats with a selectable funny, angry, or sad communication style using Groq. | `chatmoodel/app.py` | `chatmoodel/chat.py` |
| **CineSage** | Extracts information and creates a short summary from a paragraph. | `Cinesage/app.py` | `Cinesage/core.py` |
| **Embedding example** | Creates query and document embeddings with a Sentence Transformers model. | — | `embeddingmodel/embedding.py` |
| **Hugging Face example** | Experiments with hosted and local Hugging Face chat models. | — | `chatmoodel/huggingface.py` |

> The Persona AI directory is currently named `chatmoodel` in the repository. Use that spelling in commands and deployment settings.

## Repository layout

```text
.
├── Cinesage/
│   ├── app.py                 # CineSage Streamlit interface
│   └── core.py                # CineSage command-line example
├── chatmoodel/
│   ├── app.py                 # Persona AI Streamlit interface
│   ├── chat.py                # Persona AI command-line example
│   └── huggingface.py         # Hugging Face experiments
├── embeddingmodel/
│   └── embedding.py           # Sentence Transformers embedding example
├── src/
│   └── scsh/                  # Python package scaffold
├── requirements.txt           # Dependencies for the repository examples
├── pyproject.toml             # Project metadata and build configuration
└── uv.lock                    # Locked uv dependency resolution
```

## Requirements

- Python **3.14 or newer**, as specified in `pyproject.toml` and `.python-version`.
- A Groq API key to use Persona AI or CineSage.
- Internet access when calling Groq and, on the first embedding run, downloading the Hugging Face embedding model.

## Local setup

Run these commands from the repository root in PowerShell:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r .\requirements.txt
```

If PowerShell prevents virtual-environment activation, see Microsoft's guidance for your execution policy or use the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
```

## Configure the Groq API key

Create a `.env` file in the repository root:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

The apps load this value locally through `python-dotenv`. Keep the key private: **do not commit `.env`, paste the key into source code, or expose it in screenshots or logs.** The repository's `.gitignore` excludes `.env`.

## Run the apps and examples

Start either browser app from the repository root:

```powershell
streamlit run .\chatmoodel\app.py
```

```powershell
streamlit run .\Cinesage\app.py
```

Run the command-line examples:

```powershell
python .\chatmoodel\chat.py
python .\Cinesage\core.py
```

Run the embedding example:

```powershell
python .\embeddingmodel\embedding.py
```

The first embedding run downloads `sentence-transformers/all-MiniLM-L6-v2`. The Hugging Face chat example is experimental and may require additional model access, configuration, or local compute; it is separate from the two Streamlit apps.

## Deploy the Streamlit apps for free

[Streamlit Community Cloud](https://share.streamlit.io/) can deploy both apps from this GitHub repository as separate applications.

### Prepare app dependencies

The root contains both `uv.lock` and `requirements.txt`. Community Cloud checks dependency files in priority order, so it may select the root lockfile instead of the root requirements. To give each deployed app only the packages it imports, create a `requirements.txt` beside each app entry point.

Create `chatmoodel/requirements.txt`:

```text
streamlit
langchain-core
langchain-groq
python-dotenv
```

Create `Cinesage/requirements.txt` with the same contents:

```text
streamlit
langchain-core
langchain-groq
python-dotenv
```

Commit and push these files along with the app code to GitHub.

### Deploy each app

1. Sign in at [share.streamlit.io](https://share.streamlit.io/) and choose **Create app**.
2. Select this GitHub repository and the branch containing your code.
3. Use `chatmoodel/app.py` as the entry point for Persona AI. Repeat the process with `Cinesage/app.py` for CineSage.
4. In **Advanced settings**, choose a Python version supported by Community Cloud (Python 3.12 is the current default).
5. In the **Secrets** field for each app, add:

   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   ```

6. Deploy. Each app receives its own `*.streamlit.app` URL.

Free hosting and Groq API availability or quotas may change. Check the providers' current plans and limits before relying on these apps for production use.

## Development notes

- Run Streamlit commands from the repository root so file paths behave consistently locally and in Community Cloud.
- Keep credentials in `.env` locally and in the host's secrets manager when deployed.
- `test.py` currently prints the installed LangChain version; it is a small diagnostic script, not a comprehensive test suite.
- The project is experimental. Review model availability and package compatibility when updating dependencies.

## License

No license is currently specified. Unless a license is added, reuse and redistribution permissions are not granted by this repository.
