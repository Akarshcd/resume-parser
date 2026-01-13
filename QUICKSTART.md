# 🚀 Quick Start - Resume Parser

## One-Time Setup (5 minutes)

```bash
# Run setup script
./setup.sh

# Or manually:
source ml-env/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

## Complete Workflow

### 1️⃣ Data Preparation (10 minutes)

```bash
# Add 100+ PDF resumes to data/raw_resumes/
# Then extract text:
python src/preprocess.py
```

### 2️⃣ Start Annotation (20-25 hours total)

```bash
# Prepare data for Label Studio
python src/setup_label_studio.py

# Start Label Studio
label-studio start
# Opens at http://localhost:8080
```

**In Label Studio:**
1. Create project → Name it "Resume Parser"
2. Import data → Upload `data/label_studio_import.json`
3. Settings → Labeling Interface → Import `label_studio_config.xml`
4. Start annotating (read `ANNOTATION_GUIDE.md` first!)

**Annotation Tips:**
- 10-15 minutes per resume
- Do 10-20 resumes per day
- Take breaks every 20 resumes
- Review quality periodically

### 3️⃣ Export & Convert (2 minutes)

```bash
# In Label Studio: Export → JSON → Save as data/label_studio_export.json

# Convert to spaCy format
python src/convert_to_spacy.py
```

### 4️⃣ Train Model (30-60 minutes)

```bash
python src/train.py

# Training will show progress and metrics
# Model saved to: models/resume_ner/model-best/
```

### 5️⃣ Test & Use (< 1 minute)

```bash
# Demo on sample resume
python src/predict.py

# Use in your code:
# See README.md for API usage
```

## 📊 What to Expect

| Stage | Time Required | Output |
|-------|--------------|---------|
| Setup | 5 min | Environment ready |
| Text Extraction | 5-10 min | 100+ .txt files |
| Annotation | 20-25 hours | Labeled dataset |
| Training | 30-60 min | NER model |
| Inference | < 1 sec/resume | Structured data |

## 🎯 Quality Targets

**Minimum for decent model:**
- 100 annotated resumes
- 80%+ F1-score

**Good performance:**
- 200+ annotated resumes
- 85%+ F1-score

**Excellent performance:**
- 500+ annotated resumes
- 90%+ F1-score

## 🔑 Key Commands Cheatsheet

```bash
# Activate environment
source ml-env/bin/activate

# Extract PDFs to text
python src/preprocess.py

# Prepare annotation data
python src/setup_label_studio.py

# Start annotation tool
label-studio start

# Convert annotations
python src/convert_to_spacy.py

# Train model
python src/train.py

# Test model
python src/predict.py

# Check files
ls data/raw_resumes/           # PDFs here
ls data/labeled/raw_text/      # Text files here
ls data/training/              # Training data here
ls models/resume_ner/          # Trained model here
```

## 🐛 Common Issues & Fixes

### Label Studio won't start
```bash
pkill -f label-studio
label-studio start --port 8080
```

### Training fails
```bash
# Check data exists
ls data/training/train.spacy
ls data/training/dev.spacy

# Regenerate training data
python src/convert_to_spacy.py
```

### Model not found
```bash
# Check model location
ls models/resume_ner/model-best

# Retrain if missing
python src/train.py
```

### Import errors
```bash
pip install --force-reinstall -r requirements.txt
```

## 📈 Monitoring Training

During training, watch for:
- **Loss decreasing** (good!)
- **F-score increasing** (good!)
- **Overfitting** (train F-score >> dev F-score)

If overfitting:
- Add more training data
- Increase dropout in config.cfg
- Early stopping (reduce max_steps)

## 🎓 Learning Path

**Week 1**: Understand NER, annotate 50 resumes
**Week 2**: Annotate remaining 50+, train first model
**Week 3**: Error analysis, improve annotations
**Week 4**: Retrain, build inference pipeline

## 📚 Files Reference

| File | Purpose |
|------|---------|
| `README.md` | Complete documentation |
| `ANNOTATION_GUIDE.md` | How to label entities |
| `QUICKSTART.md` | This file |
| `requirements.txt` | Python dependencies |
| `config.cfg` | Model architecture |
| `label_studio_config.xml` | UI configuration |

## 💡 Pro Tips

1. **Start small**: Annotate 20 resumes, train, see results
2. **Iterate**: Add more data based on errors
3. **Consistency**: Use same rules throughout
4. **Quality > Quantity**: 100 good annotations > 200 rushed ones
5. **Document edge cases**: Note unusual formats

## 🎯 Success Checklist

- [ ] Setup completed, dependencies installed
- [ ] PDFs extracted to text (100+ files)
- [ ] Label Studio running and configured
- [ ] Annotation guidelines understood
- [ ] 50+ resumes annotated
- [ ] 100+ resumes annotated (minimum)
- [ ] Data converted to spaCy format
- [ ] Model trained successfully
- [ ] F1-score > 80%
- [ ] Demo prediction working
- [ ] Ready for production use

## 🚀 Ready to Start?

```bash
# Let's go!
./setup.sh
```

Then follow steps 1-5 above.

Good luck! 🎉
