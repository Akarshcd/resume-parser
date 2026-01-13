"""
Train the custom NER model using spaCy
"""
import subprocess
import sys

def train_model():
    """
    Train spaCy NER model using config file
    """
    print("🚀 Starting training...")
    print("=" * 60)

    # Train using spaCy CLI
    cmd = [
        sys.executable, "-m", "spacy", "train",
        "config.cfg",
        "--output", "models/resume_ner",
        "--paths.train", "data/training/train.spacy",
        "--paths.dev", "data/training/dev.spacy",
        "--gpu-id", "-1"  # Use -1 for CPU, 0 for GPU
    ]

    try:
        subprocess.run(cmd, check=True)
        print("\n" + "=" * 60)
        print("✅ Training complete!")
        print("📁 Model saved to: models/resume_ner/model-best")
        print("\nNext steps:")
        print("1. Test the model with: python src/predict.py")
        print("2. Evaluate metrics in the output folder")
    except subprocess.CalledProcessError as e:
        print(f"❌ Training failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    train_model()
