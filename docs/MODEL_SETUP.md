# Model Setup Guide

This guide explains how to download and configure the AudioCraft models for the SFX Agent.

## Model Storage Location

All models are stored in the `models/` directory in the project root. This directory is excluded from git to save repository space.

## Downloading Models

### Method 1: Automatic Download (Recommended)

The models will be automatically downloaded on first use. Run the download script:

```bash
python download_models.py
```

This will:
- Download the `facebook/audiogen-medium` model (~1.5-2GB)
- Store it in the `models/` directory
- Verify the download was successful

### Method 2: Manual Download

If you prefer to download manually or need to use a different model variant:

```python
from audiocraft.models import AudioGen

# This will download to the models/ directory
model = AudioGen.get_pretrained('facebook/audiogen-medium', cache_dir='./models')
```

## Available Model Variants

### AudioGen Models

| Model | Size | Parameters | Quality | Speed |
|-------|------|------------|---------|-------|
| `audiogen-small` | ~500MB | ~300M | Lower | Fast |
| `audiogen-medium` | ~1.5GB | ~1.5B | Good | Medium |
| `audiogen-large` | ~3GB | ~3B | Best | Slow |

**Default:** `audiogen-medium` (recommended for most use cases)

## Changing Models

To use a different model, edit `sfx_agent.py`:

```python
# Line where model is loaded
self.model = AudioGen.get_pretrained(
    'facebook/audiogen-small',  # Change this
    cache_dir=self.model_cache_dir
)
```

## Storage Requirements

- **audiogen-small:** ~500MB disk space
- **audiogen-medium:** ~1.5-2GB disk space
- **audiogen-large:** ~3GB disk space

Plus additional space for:
- Python packages: ~200MB
- Generated audio files: Varies

## GPU Requirements

| Model | Minimum VRAM | Recommended VRAM |
|-------|--------------|------------------|
| Small | 4GB | 8GB |
| Medium | 8GB | 16GB |
| Large | 16GB | 24GB |

**CPU Mode:** All models can run on CPU but will be significantly slower (10-30x slower than GPU).

## Model Cache Directory Structure

```
models/
├── models--facebook--audiogen-medium/
│   ├── snapshots/
│   │   └── [hash]/
│   │       ├── compression_state_dict.bin
│   │       ├── state_dict.bin
│   │       └── config.json
│   └── refs/
└── ... (other cached models)
```

## Troubleshooting

### Download Fails

If download fails due to network issues:

```bash
# Retry with increased timeout
export HF_HUB_TIMEOUT=300
python download_models.py
```

### Out of Disk Space

Use a smaller model variant or increase available disk space.

### CUDA Out of Memory

If you get GPU memory errors:
1. Use a smaller model (e.g., `audiogen-small`)
2. Reduce batch size
3. Use CPU mode (set `device='cpu'`)

### Model Not Found

Ensure you have internet connection on first run. Models are downloaded from Hugging Face Hub.

## Offline Usage

After initial download, the agent can run offline. Just ensure:
1. Models are already cached in `models/` directory
2. No network is required for generation

## License

AudioCraft models are released under **CC-BY-NC 4.0** license:
- ✅ Free for research and non-commercial use
- ❌ Commercial use requires permission from Meta

See: https://github.com/facebookresearch/audiocraft/blob/main/LICENSE

## References

- [AudioCraft GitHub](https://github.com/facebookresearch/audiocraft)
- [AudioCraft Documentation](https://facebookresearch.github.io/audiocraft/)
- [Hugging Face Model Hub](https://huggingface.co/facebook/audiogen-medium)
