# Developer Setup Guide

This guide will help you set up the resume parser project on your local machine.

## Prerequisites

- Python 3.8 or higher
- Git
- 4GB+ RAM recommended for training models

## Initial Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd resume-parser
```

### 2. Create Virtual Environment

```bash
python3 -m venv ml-env
source ml-env/bin/activate  # On Windows: ml-env\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Download spaCy Model

```bash
python -m spacy download en_core_web_sm
```

## Configuration

### 1. Create Configuration File

Copy the example configuration and customize it:

```bash
cp config.cfg.example config.cfg  # If example exists
# OR create config.cfg with your settings
```

Edit `config.cfg` with your paths and settings:
- Data directories
- Model output paths
- Training parameters

### 2. Set Up Data Directory

Create the required directory structure:

```bash
mkdir -p data/raw
mkdir -p data/processed
mkdir -p models
```

## Project Structure

```
resume-parser/
├── src/                    # Source code
│   ├── preprocess.py      # Data preprocessing
│   ├── train.py           # Model training
│   ├── predict.py         # Inference
│   ├── convert_to_spacy.py # Format conversion
│   └── setup_label_studio.py # Annotation setup
├── data/                  # Data files (ignored by git)
├── models/                # Trained models (ignored by git)
├── notebooks/             # Jupyter notebooks (ignored by git)
├── ml-env/                # Virtual environment (ignored by git)
├── requirements.txt       # Python dependencies
├── config.cfg             # Configuration (ignored by git)
└── setup.sh              # Quick setup script
```

## Quick Start

For a faster setup, you can use the automated setup script:

```bash
chmod +x setup.sh
./setup.sh
```

This script will:
- Create virtual environment
- Install dependencies
- Download required models
- Set up directory structure

## Annotation with Label Studio (Optional)

If you need to annotate data:

### 1. Install Label Studio

```bash
pip install label-studio
```

### 2. Start Label Studio

```bash
label-studio start
```

### 3. Configure Project

- Access Label Studio at http://localhost:8080
- Create a new project
- Import the labeling configuration from `label_studio_config.xml` (if available)
- Import your resume data

## Running the Pipeline

### 1. Preprocess Data

```bash
python src/preprocess.py
```

### 2. Train Model

```bash
python src/train.py
```

### 3. Make Predictions

```bash
python src/predict.py --input path/to/resume.txt
```

## Troubleshooting

### Common Issues

**Virtual environment not activating:**
- Ensure you're using the correct activation command for your OS
- Check Python is installed and in PATH

**spaCy model not found:**
```bash
python -m spacy download en_core_web_sm
```

**Permission denied on setup.sh:**
```bash
chmod +x setup.sh
```

**Import errors:**
- Verify virtual environment is activated
- Reinstall requirements: `pip install -r requirements.txt`

## Development Workflow

1. **Activate Environment**
   ```bash
   source ml-env/bin/activate
   ```

2. **Pull Latest Changes**
   ```bash
   git pull origin main
   ```

3. **Make Changes**
   - Edit code in `src/`
   - Test your changes

4. **Commit Changes**
   ```bash
   git add .
   git commit -m "Description of changes"
   git push origin main
   ```

## Additional Resources

- [Project Overview](PROJECT_OVERVIEW.md) - Detailed project documentation
- [Annotation Guide](ANNOTATION_GUIDE.md) - How to annotate resume data
- [Quick Start](QUICKSTART.md) - Fast track guide

## Getting Help

If you encounter issues:
1. Check this setup guide
2. Review the troubleshooting section
3. Check project documentation
4. Contact the project maintainer

## Notes

- Never commit sensitive data (resumes, personal info)
- Keep your virtual environment updated
- Data files and models are git-ignored for privacy
- Configuration files contain local paths and should not be committed
