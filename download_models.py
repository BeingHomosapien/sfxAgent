#!/usr/bin/env python3
"""
Model Download Script for SFX Agent

Downloads AudioCraft models to the local models/ directory.
"""

import os
import sys
from pathlib import Path


def download_models(model_name='facebook/audiogen-medium', cache_dir='./models'):
    """
    Download AudioCraft models to local directory.

    Args:
        model_name: Name of the model to download (default: audiogen-medium)
        cache_dir: Directory to store models (default: ./models)
    """
    print(f"🎵 SFX Agent - Model Download Script")
    print(f"=" * 50)
    print(f"Model: {model_name}")
    print(f"Cache directory: {cache_dir}")
    print()

    # Create cache directory
    cache_path = Path(cache_dir)
    cache_path.mkdir(parents=True, exist_ok=True)

    try:
        print("📦 Importing AudioCraft...")
        from audiocraft.models import AudioGen
        print("✅ AudioCraft imported successfully")
        print()

        print(f"⬇️  Downloading {model_name}...")
        print("This may take a few minutes on first run...")
        print()

        # Download and load model
        model = AudioGen.get_pretrained(model_name, cache_dir=cache_dir)

        print("✅ Model downloaded successfully!")
        print()

        # Get model info
        print("📊 Model Information:")
        print(f"   Device: {model.device}")
        print(f"   Sample rate: {model.sample_rate} Hz")
        print(f"   Cache location: {cache_path.absolute()}")
        print()

        # Verify model works
        print("🧪 Testing model with sample generation...")
        model.set_generation_params(duration=1.0)  # 1 second test
        test_audio = model.generate(["test sound"])
        print("✅ Model test successful!")
        print()

        print("=" * 50)
        print("✨ Setup complete! You can now use the SFX Agent.")
        print()
        print("Next steps:")
        print("  1. Run: python sfx_agent.py")
        print("  2. Enter a sound description (e.g., 'dog barking')")
        print("  3. Generated sounds will be saved to generated_sfx/")

        return True

    except ImportError as e:
        print("❌ Error: AudioCraft not installed")
        print()
        print("Please install dependencies first:")
        print("  pip install -r requirements.txt")
        print()
        print(f"Details: {e}")
        return False

    except Exception as e:
        print(f"❌ Error downloading model: {e}")
        print()
        print("Troubleshooting:")
        print("  1. Check your internet connection")
        print("  2. Ensure you have enough disk space (~2GB)")
        print("  3. Try again with: python download_models.py")
        return False


if __name__ == "__main__":
    # Parse command line arguments
    if len(sys.argv) > 1:
        model_name = sys.argv[1]
    else:
        model_name = 'facebook/audiogen-medium'

    success = download_models(model_name)
    sys.exit(0 if success else 1)
