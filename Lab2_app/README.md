# 🔬 Model Comparison: Fine-tuned vs Pretrained

An interactive web application that compares pretrained and fine-tuned FLAN-T5 models for dialogue summarization, demonstrating the impact of task-specific training.

## ✨ Features

- **Side-by-Side Comparison**: See outputs from both models simultaneously
- **ROUGE Metrics**: Quantitative evaluation against human summaries
- **Batch Evaluation**: Test on multiple examples at once
- **Interactive UI**: Modern interface with real-time comparisons
- **Performance Visualization**: Charts and metrics showing improvement from fine-tuning

## 🚀 Live Demo

[View Live App](#) *(Link will be added after deployment)*

## 🛠️ Local Setup

### Prerequisites
- Python 3.8 or higher
- pip
- At least 4GB RAM (models are ~1GB each)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Lab2_app
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
streamlit run app.py
```

4. Open your browser and navigate to `http://localhost:8501`

## 📚 How It Works

This application demonstrates the benefits of **fine-tuning**:

1. **Pretrained Model**: FLAN-T5-base trained on general NLP tasks
2. **Fine-tuned Model**: Same model further trained on DialogSum dataset
3. **Comparison**: Side-by-side evaluation using ROUGE metrics

The app loads both models and allows you to compare their outputs on the same input dialogues.

## 📊 Evaluation Metrics

### ROUGE Scores
- **ROUGE-1**: Measures unigram overlap
- **ROUGE-2**: Measures bigram overlap  
- **ROUGE-L**: Measures longest common subsequence

Higher scores indicate better similarity to human-written summaries.

## 🎯 Use Cases

- **Research**: Compare model variants
- **Education**: Learn about fine-tuning benefits
- **Development**: Test before deploying fine-tuned models
- **Analysis**: Understand when fine-tuning helps most

## 🧰 Technologies

- **Streamlit**: Web framework
- **Hugging Face Transformers**: Model inference
- **PyTorch**: Deep learning backend
- **ROUGE**: Evaluation metrics
- **DialogSum Dataset**: Training and test data

## 🔬 Fine-tuning Details

The fine-tuned model was trained using:
- **Dataset**: DialogSum (12,460 training dialogues)
- **Framework**: Hugging Face Trainer API
- **Method**: Full fine-tuning (all parameters updated)
- **Hardware**: CPU (compatible with cloud deployment)

## 💡 Key Insights

Fine-tuning typically provides:
- ✅ Better task-specific performance
- ✅ More consistent output format
- ✅ Domain-specific knowledge
- ⚠️ Risk of overfitting to training distribution
- ⚠️ Additional computational cost

## 🤝 Contributing

Contributions are welcome! Ideas:
- Add more evaluation metrics
- Implement PEFT/LoRA comparison
- Add visualization of training curves
- Support custom model uploads

## 📄 License

Educational project based on Coursera course materials.

## 🙏 Acknowledgments

- Google for FLAN-T5
- Hugging Face for transformers library
- DialogSum dataset creators
- ROUGE metric developers
