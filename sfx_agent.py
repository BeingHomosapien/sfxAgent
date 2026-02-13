#!/usr/bin/env python3
"""
Sound Effects Agent using Meta's AudioCraft (AudioGen)
Generates sound effects from text prompts and saves them to files.
"""

import os
import torch
from audiocraft.models import AudioGen
from audiocraft.data.audio import audio_write
import google.generativeai as genai
from datetime import datetime
from pathlib import Path


class SFXAgent:
    def __init__(self, use_gemini_enhancement=False, model_cache_dir='./models'):
        """
        Initialize the Sound Effects Agent.

        Args:
            use_gemini_enhancement: Whether to use Gemini to enhance/refine prompts
            model_cache_dir: Directory to store/load models (default: ./models)
        """
        self.model_cache_dir = model_cache_dir
        print("Loading AudioGen model...")
        self.model = AudioGen.get_pretrained(
            'facebook/audiogen-medium',
            cache_dir=model_cache_dir
        )
        self.output_dir = Path('generated_sfx')
        self.output_dir.mkdir(exist_ok=True)

        self.use_gemini = use_gemini_enhancement
        if self.use_gemini:
            api_key = os.getenv('GEMINI_API_KEY')
            if api_key:
                genai.configure(api_key=api_key)
                self.gemini_model = genai.GenerativeModel( 'gemini-2.5-flash' )
                print("Gemini prompt enhancement enabled")
            else:
                print("Warning: GEMINI_API_KEY not found, disabling prompt enhancement")
                self.use_gemini = False

        print("SFX Agent ready!")

    def enhance_prompt(self, user_prompt):
        """
        Use Gemini to enhance the user's prompt for better sound generation.

        Args:
            user_prompt: The original user prompt

        Returns:
            Enhanced prompt optimized for AudioGen
        """
        if not self.use_gemini:
            return user_prompt

        enhancement_instruction = f"""
        You are a sound effects prompt expert. Given a user's description of a sound they want,
        create a concise, detailed prompt optimized for AI sound generation.

        Focus on:
        - Acoustic qualities (pitch, timbre, duration)
        - Environment/context
        - Sound characteristics (sharp, muffled, echoing, etc.)

        User's request: "{user_prompt}"

        Provide ONLY the enhanced prompt, nothing else.
        """

        try:
            response = self.gemini_model.generate_content(enhancement_instruction)
            enhanced = response.text.strip()
            print(f"Enhanced prompt: {enhanced}")
            return enhanced
        except Exception as e:
            print(f"Prompt enhancement failed: {e}. Using original prompt.")
            return user_prompt

    def generate_sound(self, prompt, duration=5.0, enhance_prompt=True):
        """
        Generate a sound effect from a text prompt.

        Args:
            prompt: Description of the sound to generate
            duration: Duration in seconds
            enhance_prompt: Whether to enhance the prompt using Gemini

        Returns:
            Path to the generated audio file
        """
        print(f"\nGenerating sound for: '{prompt}'")

        # Optionally enhance the prompt
        if enhance_prompt and self.use_gemini:
            prompt = self.enhance_prompt(prompt)

        # Set generation parameters
        self.model.set_generation_params(duration=duration)

        # Generate audio
        print("Generating audio...")
        with torch.no_grad():
            wav = self.model.generate([prompt])

        # Create filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_prompt = "".join(c if c.isalnum() or c in (' ', '_') else '_' for c in prompt[:50])
        safe_prompt = safe_prompt.replace(' ', '_')
        filename = f"{timestamp}_{safe_prompt}"

        # Save audio
        output_path = self.output_dir / filename
        audio_write(
            str(output_path),
            wav[0].cpu(),
            self.model.sample_rate,
            strategy="loudness",
            loudness_compressor=True
        )

        final_path = f"{output_path}.wav"
        print(f"✓ Sound effect saved to: {final_path}")

        return final_path

    def batch_generate(self, prompts, duration=5.0):
        """
        Generate multiple sound effects from a list of prompts.

        Args:
            prompts: List of prompt descriptions
            duration: Duration in seconds for each sound

        Returns:
            List of paths to generated audio files
        """
        results = []
        for i, prompt in enumerate(prompts, 1):
            print(f"\n[{i}/{len(prompts)}]")
            path = self.generate_sound(prompt, duration)
            results.append(path)

        print(f"\n✓ Generated {len(results)} sound effects")
        return results


def main():
    """Interactive command-line interface for the SFX Agent."""
    import sys

    print("=" * 60)
    print("  Sound Effects Agent - AudioCraft Edition")
    print("=" * 60)

    # Initialize agent with Gemini enhancement
    agent = SFXAgent(use_gemini_enhancement=True)

    print("\nCommands:")
    print("  - Type a sound description to generate")
    print("  - 'batch' to generate multiple sounds")
    print("  - 'quit' to exit")
    print()

    while True:
        try:
            user_input = input("SFX> ").strip()

            if not user_input:
                continue

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break

            if user_input.lower() == 'batch':
                print("\nEnter prompts (one per line, empty line to finish):")
                prompts = []
                while True:
                    line = input(f"  {len(prompts)+1}> ").strip()
                    if not line:
                        break
                    prompts.append(line)

                if prompts:
                    duration = input("Duration per sound (seconds, default 5): ").strip()
                    duration = float(duration) if duration else 5.0
                    agent.batch_generate(prompts, duration)
                continue

            # Single sound generation
            duration_input = input("Duration (seconds, default 5): ").strip()
            duration = float(duration_input) if duration_input else 5.0

            agent.generate_sound(user_input, duration)

        except KeyboardInterrupt:
            print("\n\nInterrupted. Type 'quit' to exit.")
        except Exception as e:
            print(f"Error: {e}")
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    main()
