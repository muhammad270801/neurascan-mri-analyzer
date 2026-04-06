# NeuraScan — AI Brain MRI Analyzer

An AI-powered web app that analyzes brain MRI scans for tumor detection using Claude Vision. Upload any brain MRI image and get a detailed analysis with verdict, confidence score, tumor type, location, and medical recommendations.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask)
![Claude Vision](https://img.shields.io/badge/Claude-Vision_AI-orange)
![Medical AI](https://img.shields.io/badge/Domain-Medical_AI-red)

> ⚠️ For educational and research purposes only. Not a substitute for professional medical diagnosis.

---

## Features
- Upload brain MRI images (PNG, JPG, JPEG)
- Claude AI visually examines the MRI scan
- Detects: Glioma / Meningioma / Pituitary tumors / No tumor
- Returns confidence score, tumor location, size estimate
- AI observations + medical recommendation
- Drag and drop upload support

## Tech Stack
| Component | Technology |
|-----------|-----------|
| Backend | Python, Flask |
| AI Vision | Claude claude-opus-4-5 (Anthropic) |
| Image Processing | Base64 encoding |
| Frontend | HTML, CSS, Vanilla JS |

## Setup
```bash
git clone https://github.com/muhammad270801/neurascan-mri-analyzer.git
cd neurascan-mri-analyzer
pip install -r requirements.txt
```
Create `.env` file:
```
ANTHROPIC_API_KEY=your_key_here
```
Run:
```bash
python app.py
```

## Test MRI Images
Download free brain MRI samples from:
- [Kaggle Brain Tumor Dataset](https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset)
- Google Images: search "brain MRI glioma"

## What I Learned
- Integrating Claude Vision API for medical image analysis
- Base64 image encoding for API transmission
- Building AI-powered medical tools with Flask
- Handling file uploads and validation
- Real-world AI application development

## Author
**Muhammad Bin Ansar**
- GitHub: [@muhammad270801](https://github.com/muhammad270801)
- BS Artificial Intelligence — 6th Semester
