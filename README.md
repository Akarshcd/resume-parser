# Resume Parser - Custom NER Model

A machine learning-based resume parser that extracts structured information using a custom Named Entity Recognition (NER) model built with spaCy.

## 🎯 Project Goal

Extract structured data from resumes:
- Name, Email, Phone
- Education (Degree, University, Year, CGPA)
- Skills
- Experience (Companies, Designations, Years)
- Projects, Certifications, Location

## 🏗️ Architecture

```
PDF Resumes → Text Extraction → Manual Annotation → Model Training → Inference Pipeline
```

## 📁 Project Structure

```
resume-parser/
├── data/
│   ├── raw_resumes/           # Original PDF files
│   ├── labeled/
│   │   └── raw_text/          # Extracted text files
│   ├── training/              # Converted training data
│   ├── label_studio_import.json
│   └── label_studio_export.json
├── models/
│   └── resume_ner/            # Trained model
├── notebooks/                 # Jupyter notebooks
├── src/
│   ├── preprocess.py          # PDF to text extraction
│   ├── setup_label_studio.py # Prepare annotation data
│   ├── convert_to_spacy.py   # Convert annotations
│   ├── train.py               # Train the model
│   └── predict.py             # Inference pipeline
├── config.cfg                 # spaCy training config
├── label_studio_config.xml    # Annotation interface
├── requirements.txt
└── README.md
```

## 🚀 Quick Start Guide

### Step 1: Install Dependencies

```bash
# Activate your virtual environment
source ml-env/bin/activate  # On Mac/Linux
# ml-env\Scripts\activate   # On Windows

# Install required packages
pip install -r requirements.txt

# Download spaCy English model
python -m spacy download en_core_web_sm
```

### Step 2: Extract Text from PDFs

```bash
# Place your PDF resumes in data/raw_resumes/
# Then extract text:
python src/preprocess.py
```

This will create text files in `data/labeled/raw_text/`

### Step 3: Prepare Data for Annotation

```bash
python src/setup_label_studio.py
```

This creates `data/label_studio_import.json` with all your resumes.

### Step 4: Start Label Studio

```bash
label-studio start
```

This will open Label Studio in your browser at `http://localhost:8080`

### Step 5: Annotate Resumes

1. **Create a new project** in Label Studio
2. **Import data**: Upload `data/label_studio_import.json`
3. **Configure labeling interface**:
   - Go to Settings → Labeling Interface
   - Import the XML config from `label_studio_config.xml`
4. **Start annotating**:
   - Follow the guidelines in `ANNOTATION_GUIDE.md`
   - Aim for at least 100 annotated resumes
   - Take breaks to maintain quality

**Time estimate**: 10-15 minutes per resume

### Step 6: Export Annotations

1. In Label Studio, click **Export**
2. Select **JSON** format
3. Save as `data/label_studio_export.json`

### Step 7: Convert to spaCy Format

```bash
python src/convert_to_spacy.py
```

This creates:
- `data/training/train.spacy` (80% of data)
- `data/training/dev.spacy` (20% of data)

### Step 8: Train the Model

```bash
python src/train.py
```

Training will take 30-60 minutes depending on your hardware.

The model will be saved to `models/resume_ner/model-best/`

### Step 9: Test the Model

```bash
python src/predict.py
```

This will run a demo on a sample resume and show extracted entities.

## 📊 Expected Results

With 100+ annotated resumes, you should see:
- **Precision**: 80-90% (how many extracted entities are correct)
- **Recall**: 75-85% (how many actual entities were found)
- **F1-Score**: 80-87% (harmonic mean of precision and recall)

## 🔧 Using the Model

### Python API

```python
import spacy
from src.predict import parse_resume

# Load model
nlp = spacy.load("models/resume_ner/model-best")

# Parse resume
resume_data, entities = parse_resume("path/to/resume.pdf", nlp)

print(resume_data)
```

### Output Format

```json
{
  "Applicant Name": "John Doe",
  "Email of Applicant": "john.doe@email.com",
  "Phone Number": "+91-9876543210",
  "Highest Educational Qualification": "B.Tech from IIT Delhi",
  "Years of Experience": "5 years",
  "City / Country": "Mumbai, India",
  "Skills": ["Python", "Machine Learning", "Docker"],
  "Companies": ["Google", "Microsoft"],
  "Projects": ["E-commerce Platform", "ML Pipeline"]
}
```

## 🎓 Learning Resources

### What You'll Learn

1. **NLP Concepts**:
   - Named Entity Recognition (NER)
   - Token classification
   - Text preprocessing

2. **spaCy Framework**:
   - Pipeline architecture
   - Custom model training
   - Model evaluation

3. **Data Annotation**:
   - Creating quality training data
   - Annotation guidelines
   - Inter-annotator agreement

4. **ML Pipeline**:
   - Data preparation
   - Train/dev/test splits
   - Model evaluation metrics

### Key ML Concepts

- **Token**: Individual words/punctuation
- **Entity**: Meaningful information (NAME, EMAIL, etc.)
- **NER**: Finding and classifying entities in text
- **Precision**: Of extracted entities, how many are correct?
- **Recall**: Of all entities in text, how many did we find?
- **F1-Score**: Balance between precision and recall

## 🔍 Troubleshooting

### Model not performing well?

1. **Add more training data**: Aim for 200+ resumes
2. **Check annotation quality**: Review some examples
3. **Balance entity types**: Ensure all labels are well-represented
4. **Tune hyperparameters**: Adjust `config.cfg`
5. **Try different architectures**: Use transformer models

### Label Studio not starting?

```bash
# Kill existing process
pkill -f label-studio

# Start again
label-studio start --port 8080
```

### Import errors?

```bash
# Reinstall packages
pip install --force-reinstall spacy label-studio
```

## 📈 Improving the Model

### Phase 1: Basic Model (Current)
- 100-200 annotated resumes
- spaCy's default NER architecture
- ~80-85% F1-score

### Phase 2: Enhanced Model
- 500+ annotated resumes
- Add more entity types
- ~85-90% F1-score

### Phase 3: Transformer Model
- Use spacy-transformers
- Fine-tune BERT/RoBERTa
- ~90-95% F1-score

```bash
# For Phase 3 (requires more compute)
pip install spacy-transformers
python -m spacy download en_core_web_trf
# Update config to use transformers
```

## 🤝 Contributing

This is a learning project! Feel free to:
- Experiment with different architectures
- Try different entity labels
- Add post-processing rules
- Improve the inference pipeline

## 📝 Next Steps

After building the basic model:

1. **Evaluate**: Check precision, recall, F1 on test set
2. **Error Analysis**: What mistakes is the model making?
3. **Iterate**: Add more data for problematic entity types
4. **Deploy**: Build a REST API or web interface
5. **Scale**: Process batch resumes efficiently

## 🎯 Success Metrics

- [ ] Extract text from 100+ resumes
- [ ] Annotate all resumes with consistent labels
- [ ] Train model with >80% F1-score
- [ ] Successfully parse new unseen resumes
- [ ] Build inference pipeline for production use

## 📚 Additional Resources

- [spaCy NER Guide](https://spacy.io/usage/training#ner)
- [Label Studio Documentation](https://labelstud.io/guide/)
- [NER Best Practices](https://spacy.io/universe/project/video-spacys-ner-model)

## 🐛 Known Issues

- PDFs with complex layouts may need better extraction
- OCR errors in scanned PDFs reduce accuracy
- Very diverse resume formats require more training data

## 📧 Contact

For questions or issues, review the code and refer to the guides provided.

---

**Happy Learning! 🚀**
