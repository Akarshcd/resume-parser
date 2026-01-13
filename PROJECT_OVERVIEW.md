# 📊 Resume Parser - Project Overview

## 🎯 Goal
Build a **Named Entity Recognition (NER)** model to automatically extract structured information from resumes.

## 🏗️ Architecture

```
┌─────────────────┐
│  PDF Resumes    │
│  (100+ files)   │
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│  Text Extraction    │
│  (pdfplumber)       │
└────────┬────────────┘
         │
         ▼
┌─────────────────────────┐
│  Manual Annotation      │
│  (Label Studio)         │
│  - NAME, EMAIL, PHONE   │
│  - EDUCATION, SKILLS    │
│  - EXPERIENCE, etc.     │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────┐
│  Training Data      │
│  (spaCy format)     │
│  - train.spacy      │
│  - dev.spacy        │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Model Training     │
│  (spaCy NER)        │
│  - Tok2Vec + NER    │
│  - 100 epochs       │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Trained Model      │
│  (F1 ~80-85%)       │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Inference          │
│  PDF → Structured   │
│  JSON output        │
└─────────────────────┘
```

## 📁 Project Structure

```
resume-parser/
│
├── 📖 Documentation
│   ├── README.md              # Complete guide
│   ├── QUICKSTART.md          # Fast start guide
│   ├── ANNOTATION_GUIDE.md    # How to label
│   └── PROJECT_OVERVIEW.md    # This file
│
├── ⚙️ Configuration
│   ├── requirements.txt       # Python dependencies
│   ├── config.cfg            # spaCy training config
│   ├── label_studio_config.xml # Annotation UI
│   └── setup.sh              # Setup script
│
├── 📂 Data Pipeline
│   └── data/
│       ├── raw_resumes/          # Input PDFs
│       ├── labeled/
│       │   └── raw_text/         # Extracted text (30 files)
│       ├── training/             # Converted data
│       │   ├── train.spacy       # Training set (80%)
│       │   └── dev.spacy         # Dev set (20%)
│       ├── label_studio_import.json   # For annotation
│       └── label_studio_export.json   # Annotated data
│
├── 🧠 Model
│   └── models/
│       └── resume_ner/
│           └── model-best/       # Trained model
│
├── 💻 Source Code
│   └── src/
│       ├── preprocess.py         # PDF → Text
│       ├── setup_label_studio.py # Prepare annotation
│       ├── convert_to_spacy.py   # Format conversion
│       ├── train.py              # Train model
│       └── predict.py            # Inference pipeline
│
└── 📓 Notebooks
    └── notebooks/
        └── Untitled31.ipynb      # Experiments
```

## 🔄 Complete Workflow

### Phase 1: Data Preparation ✅ (Done)
- [x] Collected 30 PDF resumes
- [x] Extracted text using pdfplumber
- [x] Created 30 text files in `data/labeled/raw_text/`

### Phase 2: Setup & Configuration ✅ (Just Completed)
- [x] Created `requirements.txt` with dependencies
- [x] Built `config.cfg` for spaCy training
- [x] Designed Label Studio interface (15 entity types)
- [x] Wrote comprehensive documentation
- [x] Created helper scripts

### Phase 3: Data Annotation ⏳ (Next - 20-25 hours)
- [ ] Start Label Studio
- [ ] Import 30+ text files
- [ ] Manually annotate entities
- [ ] Export annotated dataset
- **Goal**: 100+ annotated resumes

### Phase 4: Model Training ⏳ (30-60 min)
- [ ] Convert annotations to spaCy format
- [ ] Split into train/dev sets (80/20)
- [ ] Train custom NER model
- [ ] Evaluate on dev set
- **Target**: F1-score > 80%

### Phase 5: Evaluation & Iteration ⏳
- [ ] Test on new resumes
- [ ] Analyze errors
- [ ] Add more training data if needed
- [ ] Retrain and improve

### Phase 6: Production ⏳
- [ ] Build inference API
- [ ] Add post-processing rules
- [ ] Create batch processing script
- [ ] Deploy for use

## 🏷️ Entity Labels (15 types)

| Label | Example | Color |
|-------|---------|-------|
| NAME | "John Doe" | Red |
| EMAIL | "john@email.com" | Teal |
| PHONE | "+91-9876543210" | Blue |
| EDUCATION | "B.Tech from IIT" | Green |
| DEGREE | "B.Tech", "MBA" | Yellow |
| UNIVERSITY | "IIT Delhi" | Gray |
| YEAR | "2020-2024" | Light Blue |
| CGPA | "8.5", "85%" | Purple |
| SKILLS | "Python", "ML" | Pink |
| EXPERIENCE_YEARS | "5 years" | Orange |
| COMPANY | "Google" | Dark Purple |
| DESIGNATION | "Engineer" | Dark Green |
| PROJECT | "E-commerce App" | Cyan |
| LOCATION | "Mumbai" | Orange Red |
| CERTIFICATION | "AWS Certified" | Light Gray |

## 📊 ML Model Details

### Architecture: spaCy NER Pipeline

```
Input Text
    ↓
Tokenization
    ↓
Tok2Vec (Word Embeddings)
    ↓
NER Model (Transition-based Parser)
    ↓
Entity Recognition
    ↓
Structured Output (JSON)
```

### Model Components

1. **Tok2Vec**: Converts words to numerical vectors
   - Multi-hash embeddings
   - Maxout window encoder
   - Width: 96 dimensions

2. **NER**: Named Entity Recognition
   - Transition-based parser
   - Hidden width: 64
   - Learns entity boundaries and labels

### Training Configuration

- **Optimizer**: Adam (lr=0.001)
- **Batch Size**: 128
- **Max Epochs**: 100
- **Max Steps**: 20,000
- **Dropout**: 0.1
- **Evaluation**: Every 200 steps
- **Early Stopping**: Patience 5000

### Expected Performance

| Metric | With 100 Resumes | With 200 Resumes | With 500 Resumes |
|--------|------------------|------------------|------------------|
| Precision | 80-85% | 85-88% | 88-92% |
| Recall | 75-80% | 82-86% | 86-90% |
| F1-Score | 80-82% | 84-87% | 87-91% |

## 🎓 Learning Outcomes

### ML/AI Concepts You'll Learn

1. **Natural Language Processing (NLP)**
   - Text preprocessing
   - Tokenization
   - Named Entity Recognition

2. **Machine Learning Pipeline**
   - Data collection and preparation
   - Manual annotation and labeling
   - Train/validation/test splits
   - Model training and evaluation
   - Error analysis and iteration

3. **Deep Learning**
   - Word embeddings (Tok2Vec)
   - Neural network architectures
   - Backpropagation and optimization
   - Hyperparameter tuning

4. **Evaluation Metrics**
   - Precision, Recall, F1-score
   - Confusion matrices
   - Per-entity performance

5. **Production ML**
   - Model serialization
   - Inference pipelines
   - Batch processing
   - API development

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| PDF Extraction | pdfplumber | Extract text from PDFs |
| Annotation | Label Studio | Manual entity labeling |
| ML Framework | spaCy | NER model training |
| Language | Python 3.11 | Core programming |
| Data Format | JSON, spaCy binary | Data storage |

## ⏱️ Time Estimates

| Task | Estimated Time | Actual Time |
|------|----------------|-------------|
| Setup | 5 min | - |
| Text Extraction | 10 min | ✅ Done |
| Learning NER concepts | 2-3 hours | - |
| Annotating 100 resumes | 20-25 hours | - |
| Training model | 30-60 min | - |
| Testing & evaluation | 1-2 hours | - |
| Building inference | 2-3 hours | - |
| **TOTAL** | **~30-35 hours** | - |

## 📈 Success Metrics

### Technical Metrics
- ✅ Extract text from 100+ resumes
- ⏳ F1-score > 80% on test set
- ⏳ Precision > 80% (extracted entities are correct)
- ⏳ Recall > 75% (find most entities)
- ⏳ Inference time < 1 second per resume

### Learning Metrics
- ⏳ Understand NER fundamentals
- ⏳ Can train custom spaCy models
- ⏳ Know how to evaluate ML models
- ⏳ Built complete ML pipeline
- ⏳ Ready to tackle similar NLP problems

## 🚀 Current Status

**Phase Completed**: 2/6 (Setup & Configuration)

**Next Action**:
```bash
# Run setup
./setup.sh

# Then start annotation
label-studio start
```

**Estimated Time to Working Model**: 25-30 hours
- Annotation: 20-25 hours
- Training: 1 hour
- Testing: 2-3 hours
- Iteration: 2-3 hours

## 💡 Pro Tips for Success

1. **Quality over Speed**: Take time to annotate carefully
2. **Consistent Guidelines**: Follow the annotation guide strictly
3. **Regular Breaks**: Avoid fatigue-induced errors
4. **Start Small**: Train on 50 resumes first, then add more
5. **Error Analysis**: Learn from model mistakes
6. **Iterate**: The first model won't be perfect
7. **Document**: Note edge cases and decisions

## 🎯 Milestones

- [x] **Milestone 1**: Project setup and text extraction
- [x] **Milestone 2**: Documentation and configuration
- [ ] **Milestone 3**: Annotate 50 resumes
- [ ] **Milestone 4**: First model training (F1 > 75%)
- [ ] **Milestone 5**: Annotate 100+ resumes
- [ ] **Milestone 6**: Improved model (F1 > 80%)
- [ ] **Milestone 7**: Production-ready inference pipeline

## 📞 Questions & Help

### Common Questions

**Q: How long does annotation really take?**
A: 10-15 minutes per resume. With practice, you'll get faster.

**Q: Can I use fewer than 100 resumes?**
A: Yes, but accuracy will be lower (~70-75% F1). 100 is the minimum for decent performance.

**Q: What if my resumes have very different formats?**
A: More diverse data actually helps! The model learns to handle variations.

**Q: Can I add more entity types later?**
A: Yes! Just reannotate with new labels and retrain.

**Q: How do I improve a low-performing model?**
A: Add more training data, check annotation quality, tune hyperparameters.

## 🔗 Quick Links

- [Complete Guide](README.md)
- [Quick Start](QUICKSTART.md)
- [Annotation Guide](ANNOTATION_GUIDE.md)
- [spaCy Documentation](https://spacy.io)
- [Label Studio Docs](https://labelstud.io)

---

**Ready to build your first NER model? Let's go! 🚀**

Start with: `./setup.sh`
