# SFX Agent Documentation

Welcome to the SFX Agent documentation. This directory contains guides and references for using and developing the sound effects generation agent.

## Documentation Index

### For Users

- **[MODEL_SETUP.md](MODEL_SETUP.md)** - How to download and configure AudioCraft models

### Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Download models:
   ```bash
   python download_models.py
   ```

3. Run the agent:
   ```bash
   python sfx_agent.py
   ```

## Project Structure

```
sfxAgent/
├── sfx_agent.py           # Main agent implementation
├── download_models.py      # Model download utility
├── requirements.txt        # Python dependencies
├── README.md              # Project overview
├── .gitignore            # Git ignore rules
├── docs/                 # Documentation (you are here)
│   ├── README.md         # This file
│   └── MODEL_SETUP.md    # Model setup guide
├── models/               # Cached AI models (gitignored)
│   └── models--facebook--audiogen-medium/
├── generated_sfx/        # Generated audio files (gitignored)
│   └── *.wav
└── credentials/          # API credentials (gitignored)
    └── sfxagent-credentials.json
```

## Key Features

### 1. AI Sound Generation
Uses Meta's AudioGen model to create realistic sound effects from text descriptions.

### 2. Prompt Enhancement (Optional)
Integrates with Google's Gemini to automatically enhance prompts for better results.

### 3. Batch Processing
Generate multiple sound effects in one session.

### 4. Smart Caching
Models are cached locally for offline usage after initial download.

## Configuration

### Environment Variables

- `GEMINI_API_KEY` - Optional. Enables AI prompt enhancement
- `HF_HUB_TIMEOUT` - Hugging Face download timeout (default: 60s)

### Model Settings

Edit `sfx_agent.py` to change:
- Model variant (small/medium/large)
- Default duration
- Output directory
- Sample rate

Example:
```python
agent = SFXAgent(
    use_gemini_enhancement=True,
    model_cache_dir='./models'
)
```

## Usage Examples

### Interactive Mode

```bash
$ python sfx_agent.py
SFX> dog barking
Duration (seconds, default 5): 3
Generating sound for: 'dog barking'
✓ Sound effect saved to: generated_sfx/20260213_120000_dog_barking.wav
```

### Batch Mode

```bash
SFX> batch
Enter prompts (one per line, empty line to finish):
  1> thunder
  2> rain
  3> wind
  4> [empty line]
Duration per sound (seconds, default 5): 5
[1/3] Generating sound for: 'thunder'
...
```

### Programmatic Usage

```python
from sfx_agent import SFXAgent

# Initialize
agent = SFXAgent(use_gemini_enhancement=True)

# Generate single sound
path = agent.generate_sound("explosion", duration=3.0)

# Batch generate
paths = agent.batch_generate([
    "car engine",
    "glass breaking",
    "footsteps"
], duration=5.0)
```

## Hardware Requirements

### Minimum
- CPU: Multi-core processor
- RAM: 8GB
- Disk: 5GB free space
- GPU: Optional (runs on CPU)

### Recommended
- CPU: Modern multi-core (i5/Ryzen 5 or better)
- RAM: 16GB
- Disk: 10GB SSD
- GPU: NVIDIA GPU with 8GB+ VRAM

## Troubleshooting

### Common Issues

**Model Download Fails**
```bash
# Increase timeout
export HF_HUB_TIMEOUT=300
python download_models.py
```

**CUDA Out of Memory**
- Use smaller model: `audiogen-small`
- Reduce duration
- Switch to CPU mode

**No Sound Generated**
- Check `generated_sfx/` directory
- Verify model downloaded successfully
- Check console for error messages

### Getting Help

1. Check documentation in `docs/`
2. Review error messages carefully
3. Verify all dependencies installed
4. Ensure models downloaded correctly

## Performance Tips

1. **Use GPU** - 10-30x faster than CPU
2. **Cache models locally** - Download once, use offline
3. **Shorter durations** - Faster generation
4. **Batch mode** - More efficient for multiple sounds
5. **Disable Gemini** - Slightly faster if not needed

## License & Credits

### SFX Agent
- MIT License (this project)

### AudioCraft
- CC-BY-NC 4.0 (Meta)
- Non-commercial use only
- See: https://github.com/facebookresearch/audiocraft

### Dependencies
- PyTorch (BSD-style)
- Google Generative AI (Apache 2.0)

## Contributing

This is a personal project, but suggestions and improvements are welcome.

## Related Resources

- [AudioCraft Paper](https://arxiv.org/abs/2306.05284)
- [Meta AI Blog](https://ai.meta.com/blog/audiocraft-musicgen-audiogen-encodec-generative-ai-audio/)
- [Hugging Face Models](https://huggingface.co/facebook/audiogen-medium)
