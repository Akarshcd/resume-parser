# Resume Annotation Guide

## 📋 Overview
This guide explains how to annotate resumes for training a custom NER model.

## 🏷️ Entity Labels

### 1. **NAME** (Red)
- Full name of the candidate
- Example: "NISHIKANTA BADYAKAR", "John Smith"
- Only annotate the first occurrence

### 2. **EMAIL** (Teal)
- Email addresses
- Example: "nishitbadyakar969@gmail.com"

### 3. **PHONE** (Blue)
- Phone numbers (all formats)
- Example: "6295315585", "+91-9876543210", "(123) 456-7890"

### 4. **EDUCATION** (Green)
- Complete education qualification statements
- Example: "B.E. Civil Engineering Jadavpur university 2022-2025 7.1"

### 5. **DEGREE** (Yellow)
- Degree names only
- Example: "B.E.", "B.Tech", "Master of Science", "MBA"

### 6. **UNIVERSITY** (Gray)
- University/College names
- Example: "Jadavpur University", "MIT", "IIT Delhi"

### 7. **YEAR** (Light Blue)
- Years related to education or experience
- Example: "2022-2025", "2019", "2018"

### 8. **CGPA** (Purple)
- Grades, CGPA, percentage
- Example: "7.1", "85%", "3.8 GPA"

### 9. **SKILLS** (Pink)
- Technical and soft skills
- Example: "Python", "Machine Learning", "Leadership", "Autocad"
- Annotate each skill separately

### 10. **EXPERIENCE_YEARS** (Orange)
- Years of work experience
- Example: "3 years", "5+ years experience"

### 11. **COMPANY** (Purple Dark)
- Company/Organization names
- Example: "Google", "PWD", "Concept Dash Inc"

### 12. **DESIGNATION** (Green Dark)
- Job titles/positions
- Example: "Software Engineer", "Data Analyst", "Project Manager"

### 13. **PROJECT** (Cyan)
- Project names
- Example: "Rain Water Harvesting System", "E-commerce Platform"

### 14. **LOCATION** (Orange Red)
- Cities, states, countries
- Example: "Kolkata", "India", "Mumbai, Maharashtra"

### 15. **CERTIFICATION** (Light Gray)
- Certifications and courses
- Example: "AWS Certified", "CCCA", "PMP Certification"

## 🎯 Annotation Best Practices

### DO:
✅ Annotate complete entities (don't split names)
✅ Be consistent across all documents
✅ Annotate all occurrences of skills
✅ Include relevant context (e.g., full company name)
✅ Double-check your annotations before moving to next document

### DON'T:
❌ Don't annotate section headers (like "EDUCATION", "SKILLS")
❌ Don't overlap annotations
❌ Don't annotate partial information
❌ Don't annotate unclear/ambiguous text
❌ Don't rush - quality over speed

## 📊 Minimum Requirements

For good model performance:
- **Minimum**: 100 annotated resumes
- **Good**: 200+ annotated resumes
- **Excellent**: 500+ annotated resumes

## ⏱️ Time Estimate

- Average time per resume: 10-15 minutes
- For 100 resumes: ~20-25 hours total
- Can be done in batches over multiple days

## 💡 Tips

1. **Start with easy resumes**: Get comfortable with the tool
2. **Take breaks**: Maintain annotation quality
3. **Be consistent**: Follow the same rules throughout
4. **Use keyboard shortcuts**: Speed up the process
5. **Review periodically**: Check your earlier annotations

## 🔍 Quality Check

After every 10 resumes:
- Review your annotations
- Check for consistency
- Ensure all entity types are covered
- Fix any mistakes

## 📝 Example Annotation

```
NISHIKANTA BADYAKAR [NAME]
nishitbadyakar969@gmail.com [EMAIL]
6295315585 [PHONE]

EDUCATION
B.E. [DEGREE] Civil Engineering Jadavpur university [UNIVERSITY] 2022-2025 [YEAR] 7.1 [CGPA]

SKILLS
Autocad [SKILLS]
REVIT Software [SKILLS]
Leadership [SKILLS]

PWD [COMPANY]
Kolkata [LOCATION]
```

## ❓ Troubleshooting

**Q: Should I annotate addresses?**
A: Only city/country, not full addresses

**Q: Multiple phone numbers?**
A: Annotate all of them

**Q: Skills in a list vs paragraph?**
A: Annotate each skill separately in both cases

**Q: Unclear text due to OCR errors?**
A: Skip unclear/gibberish text

## 📞 Need Help?

If you encounter edge cases or unusual formats, make a note and maintain consistency throughout your annotation session.
