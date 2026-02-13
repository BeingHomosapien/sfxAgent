# Sound Effects Agent

An AI-powered sound effects generator using Meta's AudioCraft (AudioGen) with optional Gemini-powered prompt enhancement.

## Features

- Generate custom sound effects from text descriptions
- Optional AI prompt enhancement using Google's Gemini
- Batch generation support
- Automatic file naming and organization
- Interactive CLI interface

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Download AI models (~1.5-2GB):
```bash
python download_models.py
```

3. (Optional) Set up Gemini API for prompt enhancement:
```bash
export GEMINI_API_KEY="your-api-key-here"
```

**📚 See [docs/MODEL_SETUP.md](docs/MODEL_SETUP.md) for detailed model configuration**

## Usage

### Interactive Mode

Run the agent:
```bash
python sfx_agent.py
```

Then enter prompts like:
- "dog barking"
- "thunder and rain"
- "footsteps on gravel"
- "door creaking open"

### Programmatic Usage

```python
from sfx_agent import SFXAgent

agent = SFXAgent(use_gemini_enhancement=True)

# Generate a single sound
path = agent.generate_sound("explosion", duration=3.0)

# Generate multiple sounds
paths = agent.batch_generate([
    "car engine starting",
    "glass breaking",
    "wind howling"
], duration=5.0)
```

## Configuration

- Generated sounds are saved to `generated_sfx/` directory
- Set `GEMINI_API_KEY` in `.envrc` for prompt enhancement
- Default duration is 5 seconds

## Requirements

- Python 3.13+
- GPU recommended (CUDA-compatible) for faster generation
- ~2GB disk space for model weights

## Model

Uses `facebook/audiogen-medium` from Meta's AudioCraft library.
